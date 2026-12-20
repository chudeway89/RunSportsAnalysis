# ONE harvest of the SportyBet pre-match board per run, inside the API's rate limit.
#
# Until Dec 2 2026 the pipeline listed fixtures page by page (pcUpcomingEvents) and then fetched every fixture on its
# own (factsCenter/event) from 16 threads, twice per run: about 1,100-2,900 requests.  SportyBet then limited both
# endpoints (list: about one request per 15 s; event: about 4 per minute) and every run since got nothing.
# This module asks for the same data the way the website's own league pages do:
#   1. GET  factsCenter/sportList?productId=3&timeline=H   one request: every sport, category and tournament with
#                                                          fixtures in the next H hours, with counts
#   2. POST factsCenter/pcEvents  [{sportId, marketId:"1,18,..", tournamentId:[[...]]}]   a few tournaments and up to
#      MID_CHUNK market ids per request; the reply carries every fixture with those markets, all lines, odds and the
#      house probability (verified equal, row for row, to the per-fixture endpoint)
# About 30-80 requests for a full board, one at a time, SPORTY_PACE seconds apart.
#
# The market ids to ask for come from engine/data/tape_markets.json (built from the tape itself, and widened by
# `discover`, which looks at one full fixture per sport and adds any score-settleable market not yet listed).
#
# Usage:  python3 harvest.py [HOURS=30] [--out cache/tapeboard_<date>.json] [--board cache/board_<date>.json]
#                            [--sports football,basketball,baseball] [--no-discover] [--budget SECONDS]
# Exit status: 0 only when the harvest is complete enough to trust (see verdict()); 1 otherwise.  A failed harvest
# never leaves a half-written file behind and never reports "ok" with nothing in it.
import datetime,json,os,re,sys,time
import sporty
HERE=os.path.dirname(os.path.abspath(__file__))
MARKETS_FILE=os.path.join(HERE,'data','tape_markets.json')
# Team sports only (user directive Nov 8): football, basketball, baseball, ice hockey, handball, aussie rules,
# rugby, American football, cricket, volleyball, field hockey, bandy, floorball, futsal, water polo.
TEAM={1,2,3,4,6,7,12,13,15,16,21,23,24,26,29}
VIRT=('srl','simulated','esoccer','ebasket','virtual','cyber','2k')          # not real teams: never on the tape
JUNK=('srl','simulated','women','u19','u20','u21','u23','youth','reserve','esoccer','ebasketball','virtual','2k')
BOARD_SPORTS=('football','basketball','baseball')                            # what daily.py prices
DEFAULT_MIDS=['1','18','10','11','16','14','19','20','29','219','223','225','227','228','186','199','201','202',
              '237','238','251','256','258','340','406','410','412']
SKIP=re.compile(r'^(8002\d\d|80009\d|77\d|900[0-9]{3})$')                    # player props etc: not settleable from a score
KEEP_900={'900036','900037','900038','900052','900029','900030','900031','900032','900300','900301'}
MID_CHUNK=60          # market ids per request
TOUR_CHUNK=8          # tournaments per request ...
EVENT_CHUNK=45        # ... or fewer, once their fixtures in the window add up to this many
def settleable(mid): return (not SKIP.match(mid)) or mid in KEEP_900
def sport_no(sid):
    try: return int(str(sid).rsplit(':',1)[-1])
    except ValueError: return -1
def load_markets(path=MARKETS_FILE):
    try: return json.load(open(path))
    except Exception: return {}
def mids_for(sport,markets):
    m=[str(x) for x in (markets.get(sport) or [])]
    return m or list(DEFAULT_MIDS)
def directory(reply):
    """sportList reply -> [{sid,name,events,tournaments:[(tournament id, fixtures in window, 'Category / Tournament')]}]
    for team sports that have fixtures."""
    out=[]
    for s in reply.get('data') or []:
        if sport_no(s.get('id')) not in TEAM: continue
        tours=[(t['id'],int(t.get('eventSize') or 0),f"{c.get('name','')} / {t.get('name','')}")
               for c in s.get('categories') or [] for t in c.get('tournaments') or [] if t.get('id')]
        tours=[t for t in tours if not any(v in t[2].lower() for v in VIRT)]     # simulated leagues: never asked for, never counted
        if tours: out.append(dict(sid=s['id'],name=s.get('name',''),events=sum(t[1] for t in tours),tournaments=tours))
    return out
def plan(tours,tour_chunk=TOUR_CHUNK,event_chunk=EVENT_CHUNK):
    """Group tournaments into requests: at most tour_chunk tournaments or event_chunk fixtures each (one tournament
    larger than that goes alone)."""
    groups=[];cur=[];n=0
    for tid,size,_ in tours:
        if cur and (len(cur)>=tour_chunk or n+size>event_chunk): groups.append(cur);cur=[];n=0
        cur.append(tid); n+=size
    if cur: groups.append(cur)
    return groups
def chunks(xs,n): return [xs[i:i+n] for i in range(0,len(xs),n)]
def rows(event):
    """Open markets and active outcomes of one fixture, in the tape's row format."""
    mk=[]
    for m in event.get('markets') or []:
        if m.get('status',0)!=0: continue
        for o in m.get('outcomes') or []:
            if not o.get('isActive',1): continue
            try: mk.append({'mid':str(m['id']),'spec':m.get('specifier'),'mdesc':m.get('desc',''),'desc':o.get('desc'),
                            'odds':float(o['odds']),'p':float(o.get('probability') or 0),'oid':o['id']})
            except Exception: pass
    return mk
def merge(events,reply,sport,sid,now,end):
    """Add the fixtures of one pcEvents reply that start inside [now, end] to `events` (keyed by eventId)."""
    for t in reply.get('data') or []:
        for e in t.get('events') or []:
            st=e.get('estimateStartTime') or 0
            if not (now<=st<=end) or not e.get('eventId'): continue
            cat=((e.get('sport') or {}).get('category') or {}).get('name') or t.get('categoryName') or ''
            lg=f"{cat} / {t.get('name','')}"
            if any(v in (lg+' '+e.get('homeTeamName','')).lower() for v in VIRT): continue
            x=events.setdefault(e['eventId'],dict(sport=sport,sid=sid,eid=e['eventId'],home=e.get('homeTeamName',''),
                away=e.get('awayTeamName',''),lg=lg,start=st,size=int(e.get('totalMarketSize') or 0),_k=set(),mk=[]))
            for r in rows(e):
                k=(r['mid'],r['spec'] or '',str(r['oid']))
                if k not in x['_k']: x['_k'].add(k); x['mk'].append(r)
def fetch(sid,tids,mids,deadline,call=sporty.call,depth=0):
    """One group of tournaments x one set of market ids.  If the server cannot serve it (HTTP 5xx / timeout), ask for
    half as much: first fewer tournaments, then fewer markets - at most 3 levels deep (8 requests in place of 1), so
    an outage cannot turn one request into hundreds.  Returns the list of replies."""
    try:
        return [call('POST','factsCenter/pcEvents',body=[{'sportId':sid,'marketId':','.join(mids),'tournamentId':[tids]}],
                     deadline=deadline,bulk=True,timeout=90)]
    except sporty.TooBig:
        if depth>=3: raise
        if len(tids)>1:
            h=len(tids)//2; return fetch(sid,tids[:h],mids,deadline,call,depth+1)+fetch(sid,tids[h:],mids,deadline,call,depth+1)
        if len(mids)>6:
            h=len(mids)//2; return fetch(sid,tids,mids[:h],deadline,call,depth+1)+fetch(sid,tids,mids[h:],deadline,call,depth+1)
        raise
def harvest(hours=30,sports=None,budget=1500,call=sporty.call,clock=time.monotonic,now_ms=None,markets=None,log=print):
    """Returns (events, summary).  summary: expected/got fixtures per sport, failed requests, request counts."""
    t0=clock(); deadline=t0+budget
    now=now_ms if now_ms is not None else time.time()*1000; end=now+hours*3600*1000
    markets=load_markets() if markets is None else markets
    S=dict(hours=hours,sports={},failed=[],requests=0,aborted='')
    # timeline is in whole hours and the directory is only used to choose tournaments: ask a little wider, filter exactly
    dirs=directory(call('GET',f'factsCenter/sportList?productId=3&timeline={int(hours)+1}',deadline=deadline))
    if sports: dirs=[d for d in dirs if d['name'].lower() in sports]
    events={}; streak=0
    for d in sorted(dirs,key=lambda d:0 if d['name'].lower()=='football' else 1):
        name=d['name'].lower(); mids=mids_for(name,markets); before=len(events); bad=0; n=0
        for tids in plan(d['tournaments']):
            for mc in chunks(mids,MID_CHUNK):
                try:
                    for reply in fetch(d['sid'],tids,mc,deadline,call): merge(events,reply,name,d['sid'],now,end)
                    n+=1; streak=0
                except sporty.DeadlineExceeded as ex:
                    S['aborted']=f'time budget of {budget}s spent during {name}: {ex}'; break
                except sporty.RateLimited as ex:
                    S['aborted']=f'still rate limited during {name}: {ex}'; break
                except sporty.FetchFailed as ex:
                    bad+=1; S['failed'].append(f'{name} {len(tids)} tournaments x {len(mc)} markets: {str(ex)[:160]}')
                    streak+=1
                    if streak>=3: S['aborted']=f'3 requests in a row failed during {name}: {str(ex)[:160]}'; break   # the API is down or blocking us: stop asking
            if S['aborted']: break
        got=len(events)-before
        S['sports'][name]=dict(listed=d['events'],got=got,requests=n,failed=bad,markets=len(mids))
        log(f"[harvest] {name}: {got} fixtures (directory lists {d['events']}), {n} requests ok, {bad} failed",flush=True)
        if S['aborted']: break
    out=[]
    for e in events.values():
        e.pop('_k'); e['ko']=datetime.datetime.fromtimestamp(e['start']/1000,datetime.timezone.utc).strftime('%m-%d %H:%M')
        e['fx']=e['home']+' v '+e['away']; out.append(e)
    out.sort(key=lambda e:(e['start'],e['eid']))
    S.update(events=len(out),outcomes=sum(len(e['mk']) for e in out),no_markets=sum(1 for e in out if not e['mk']),
             listed=sum(v['listed'] for v in S['sports'].values()),seconds=round(clock()-t0,1))
    return out,S
def verdict(S,min_events=10,min_share=0.3):
    """Why this harvest cannot be trusted ('' when it can).  The directory count includes simulated leagues that we
    drop, so the share test is deliberately loose; an aborted run, a sport that listed fixtures and returned none, or
    many fixtures without a single market are failures."""
    if S.get('aborted'): return S['aborted']
    if not S.get('sports'): return 'the sport directory listed no team sport at all'
    if S['events']<min_events: return f"only {S['events']} fixtures harvested (floor {min_events})"
    if S['events']<min_share*S['listed']: return f"only {S['events']} fixtures against {S['listed']} listed in the directory"
    empty=[k for k,v in S['sports'].items() if v['listed']>=5 and v['got']==0]
    if empty: return 'no fixtures returned for: '+', '.join(empty)
    if S['failed'] and len(S['failed'])>0.1*max(1,sum(v['requests']+v['failed'] for v in S['sports'].values())):
        return f"{len(S['failed'])} requests failed: {S['failed'][0]}"
    if S['no_markets']>0.3*S['events']: return f"{S['no_markets']} of {S['events']} fixtures came back without markets"
    return ''
def board_view(events,now_ms,sports=BOARD_SPORTS,lead_min=30):
    """The slice daily.py prices: football/basketball/baseball, no women/youth/reserve/simulated, not about to start."""
    return [e for e in events if e['sport'] in sports and e['start']>=now_ms+lead_min*60*1000
            and not any(j in (e['lg']+' '+e['home']+' '+e['away']).lower() for j in JUNK)]
def write_json(path,obj):
    os.makedirs(os.path.dirname(os.path.abspath(path)),exist_ok=True)
    tmp=path+'.tmp'; json.dump(obj,open(tmp,'w')); os.replace(tmp,path)
def discover(events,markets,deadline,call=sporty.call,per_run=8,log=print,path=MARKETS_FILE):
    """Look at ONE full fixture per sport (the one with the most markets) and add any settleable market id that the
    list does not have yet.  Best effort: at most per_run requests, failures are only logged.  Returns ids added."""
    best={}
    for e in events:
        if e.get('size',0)>best.get(e['sport'],(0,None))[0]: best[e['sport']]=(e['size'],e['eid'])
    added={}
    for sport,(_,eid) in sorted(best.items(),key=lambda kv:-kv[1][0])[:per_run]:
        try: d=call('GET',f'factsCenter/event?eventId={eid}&productId=3',deadline=deadline,tries=2)
        except sporty.FetchFailed as ex: log(f'[harvest] discover {sport}: {str(ex)[:120]}'); continue
        seen={str(m['id']) for m in (d.get('data') or {}).get('markets') or [] if m.get('id') is not None}
        have=set(mids_for(sport,markets)) if markets.get(sport) else set()
        new=sorted((m for m in seen-have if settleable(m)),key=lambda m:(len(m),m))
        if new or not markets.get(sport):
            markets[sport]=(markets.get(sport) or [])+new; added[sport]=new
    if added:
        write_json(path,markets); log('[harvest] new market ids: '+', '.join(f'{k} +{len(v)}' for k,v in added.items()))
    return added
def markets_from_tape(days=45):
    """Market ids per sport, most frequent first, from the committed tape (what we have actually been able to settle)."""
    import collections,csv,gzip
    from tapelib import tape_files,file_date
    lo=(datetime.date.fromisoformat(max(file_date(f) for f in tape_files()))-datetime.timedelta(days=days)).isoformat()
    C=collections.defaultdict(collections.Counter)
    for f in tape_files():
        if file_date(f)<lo: continue
        with gzip.open(f,'rt') as g:
            for r in csv.reader(g):
                if len(r)>5 and settleable(r[5]): C[r[1]][r[5]]+=1
    return {sp:[m for m,_ in c.most_common()] for sp,c in C.items()}
def main(argv):
    a=list(argv); opt={}
    if '--rebuild-markets' in a:
        m=markets_from_tape(); write_json(MARKETS_FILE,m); print({k:len(v) for k,v in m.items()}); return 0
    for flag in ('--out','--board','--sports','--budget','--summary'):
        if flag in a: i=a.index(flag); opt[flag]=a[i+1]; del a[i:i+2]
    nodisc='--no-discover' in a; a=[x for x in a if x!='--no-discover']
    hours=float(a[0]) if a else 30
    day=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
    out=opt.get('--out') or os.path.join(HERE,'cache',f'tapeboard_{day}.json')
    sports=[s.strip().lower() for s in opt['--sports'].split(',')] if opt.get('--sports') else None
    budget=float(opt.get('--budget',1500)); t0=time.monotonic(); now=time.time()*1000
    for stale in (out,opt.get('--board')):                       # a file from an earlier run must not pass for this one
        if stale and os.path.exists(stale): os.remove(stale)
    markets=load_markets()
    try: events,S=harvest(hours,sports,budget,now_ms=now,markets=markets)
    except sporty.FetchFailed as ex:
        events,S=[],dict(hours=hours,sports={},failed=[],events=0,outcomes=0,no_markets=0,listed=0,aborted=f'sport directory: {ex}')
    why=verdict(S); S['ok']=not why; S['why']=why
    S['requests']=sporty.PACER.requests; S['rate_limit_replies']=sporty.PACER.limited
    if events:                                                   # partial data is still data: keep it, but say so
        write_json(out,events)
        if opt.get('--board'): write_json(opt['--board'],board_view(events,now))
    if events and not why and not nodisc:
        try: discover(events,markets,deadline=t0+budget+120)
        except Exception as ex: print('[harvest] discover skipped:',repr(ex)[:160])
        S['requests']=sporty.PACER.requests
    write_json(opt.get('--summary') or os.path.join(HERE,'cache','harvest_summary.json'),S)
    print(f"[harvest] {out}: {S['events']} fixtures, {S['outcomes']} outcomes, {S['requests']} requests, "
          f"{S['rate_limit_replies']} rate-limit replies, {S.get('seconds','?')}s",flush=True)
    if why: print('[harvest] FAILED:',why,file=sys.stderr,flush=True); return 1
    return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
