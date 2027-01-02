# FORECAST SCORECARD (runs nightly after settle_tickets.py; no network, no LLM).
# Grades the legs we actually put on tickets (papertrade/legs.jsonl) the way a forecaster is graded:
#   1. Brier score and log loss of the house probability, of the raw price, and of our own logged forecasts
#      (papertrade/forecasts.jsonl, written BEFORE kick-off by forecast_log.py), with the Brier skill score against the house.
#   2. Calibration: what we were told (house p) against what happened, in bins, with an interval per bin.
#   3. Edge against cost, per odds band: a single only pays when (win rate - house p) is larger than the margin in the
#      price.  The observed edge is shrunk towards zero by sample size (Beta prior) and its error is clustered by day,
#      because legs of one day win and lose together.  Verdict per band: PROVEN / LEAD / NOT SHOWN / LOSING.
#   4. Proof: t statistic of (edge - margin) with the bar raised for the number of bands tested (Bonferroni), and how many
#      legs are needed to prove an edge of that size against how many we have.
#   5. Closing line value: did the price move towards our side between posting and kick-off?  (settle_tickets.py stores it.)
#   6. Stake: quarter Kelly at the shrunk edge, capped per single; nothing where the edge is not at least a LEAD.
#   7. What to expect: singles resampled by day 2,000 times (median, worst 1 in 20, drawdowns).
#   8. Monitoring: rolling skill of our last forecasts, and CUSUM alarms on result - house p and on closing line value.
#   9. Forward test: legs posted from FORWARD_FROM under the frozen rules, kept sealed until FORWARD_MIN are decided.
#   Each band also gets an evidence level 1-4: win rate < profit < edge with t above the bar < closing line value + later half.
# Rows whose house p and odds disagree (hp x odds outside 0.88-1.00) are post-settlement or phantom prices and are left
# out of every number; their count is reported.
# Output: papertrade/SCORECARD.md, papertrade/scorecard.json (read by build_tickets.py for the edge gate).
import json,math,os,random,collections,datetime as dt
from statistics import NormalDist
from quant import core as Q
HERE=os.path.dirname(os.path.abspath(__file__)); PT=os.path.join(HERE,'..','papertrade')
PRIOR=40          # prior strength in legs: an observed edge counts for half once the effective sample reaches 40
STAKE_CAP=0.02    # most of the bankroll on one single, whatever Kelly says
DAY_CAP=0.15      # most of the bankroll at risk on one day's slate (one theme: the legs win and lose together)
KELLY_FRAC=0.25
LEAD_STAKE=0.005  # a lead is not proof: size small until the sample is there
T_MIN=3.0         # six months of rules and re-tests: far more ideas were tried than the bands shown, so ask for t of 3
ROLL=200          # rolling window of our own forecasts for the skill score
CUSUM_K,CUSUM_H=0.25,8.0   # day-level CUSUM: catches a shift of half a standard deviation a day; by simulation a false alarm
                           # about once in 520 days when nothing has changed (h=6 would be once in 180)
FORWARD_FROM='2027-01-03'  # legs posted from this day are the forward test of the rules as they stood on 2 Jan 2027.
FORWARD_MIN=300            # Sealed until this many are decided: no peeking, no stopping early. A rule change moves the date.
BANDS=((1.0,1.3,'<1.30'),(1.3,1.6,'1.30-1.59'),(1.6,2.2,'1.60-2.19'),(2.2,4.0,'2.20-3.99'),(4.0,1e9,'4.00+'))
def band(o):
    for lo,hi,n in BANDS:
        if lo<=o<hi: return n
def clean(l):
    """A decided leg that has an INDEPENDENT price (set by load): the forecast log's posting price or the market tape."""
    return l.get('res') in ('W','L') and bool(l.get('_src'))
def brier(rows,f): return sum((f(l)-l['y'])**2 for l in rows)/len(rows)
def logloss(rows,f):
    t=0.0
    for l in rows:
        p=min(max(f(l),1e-6),1-1e-6); t-=math.log(p) if l['y'] else math.log(1-p)
    return t/len(rows)
def clustered(rows,val):
    """Mean of val over rows and its standard error clustered by posting day."""
    n=len(rows)
    if not n: return 0.0,9.0,0
    by=collections.defaultdict(float)
    for l in rows: by[l['posted']]+=val(l)
    m=sum(by.values())/n; k=len(by)
    if k<2: return m,9.0,k
    cnt=collections.Counter(l['posted'] for l in rows)
    ss=sum((by[d]-m*cnt[d])**2 for d in by)
    return m,math.sqrt(ss*k/(k-1))/n,k
def shrink(edge,n,days):
    """Pull an observed edge towards zero.  The effective sample is the number of days, not legs, when days are few."""
    eff=min(n,days*8)
    return edge*eff/(eff+PRIOR)
def verdict(edge,se,need,h1,h2,bar=2.0):
    """PROVEN: beats the margin by `bar` standard errors and in both halves.  LEAD: beats it on average, positive in both."""
    if edge-bar*se>need and h1>need and h2>need: return 'PROVEN'
    if edge>need and h1>0 and h2>0: return 'LEAD'
    return 'LOSING' if edge+2*se<need else 'NOT SHOWN'
def t_bar(m,alpha=0.05):
    """One-sided bar on t when m ideas were tested (Bonferroni): 1 test 1.64, 5 tests 2.33, 100 tests 3.29."""
    return NormalDist().inv_cdf(1-alpha/max(m,1))
def legs_needed(net,sd,deff=1.0,z=2.33):
    """Legs needed to show a net edge (edge - margin) at one-sided p<0.01; deff inflates for legs that move together."""
    return math.inf if net<=0 else (z*sd/net)**2*deff
def kelly(p,odds):
    """Share of bankroll that grows it fastest for a single at these odds when the true chance is p (0 when there is no edge)."""
    return max(0.0,(p*odds-1)/(odds-1)) if odds>1 else 0.0
def simulate(rows,stake,paths=2000,seed=7):
    """Replay the record with days resampled with replacement.  stake(l) = share of the day's opening bankroll on leg l."""
    by=collections.defaultdict(float); risk=collections.defaultdict(float)
    for l in rows:
        st=stake(l)
        if st>0: by[l['posted']]+=st*((l['odds'] if l['y'] else 0)-1); risk[l['posted']]+=st
    days=[by[d]*min(1.0,DAY_CAP/risk[d]) for d in by if risk[d]>0]
    if len(days)<10: return None
    rnd=random.Random(seed); fin=[]; dd=[]
    for _ in range(paths):
        b=peak=1.0; worst=0.0
        for _ in range(len(days)):
            b*=max(0.0,1+rnd.choice(days)); peak=max(peak,b); worst=max(worst,1-b/peak)
        fin.append(b); dd.append(worst)
    fin.sort(); dd.sort(); q=lambda a,x:a[min(len(a)-1,int(x*len(a)))]
    return dict(days=len(days),median=q(fin,0.5),p5=q(fin,0.05),p95=q(fin,0.95),dd_median=q(dd,0.5),dd_1in20=q(dd,0.95),below_start=sum(f<1 for f in fin)/len(fin))
def load():
    """Every decided leg, priced from a source that cannot know the result.
    Until 24 Dec 2026 this used the ledger's own first-seen price and kept a leg only when 0.88 <= hp*odds <= 1.0.
    The ledger price was often recorded after the game (settlement runs twice a day; user codes arrive late), and a
    loser's price then collapses and fails that test while a winner's passes: the filter removed losers (the 776 legs it
    dropped won 50% against 71% expected) and produced a "+6pp edge" that does not exist (audit_edge.py; panel 24 Dec).
    Now: price = forecast log at posting, else the last tape price stored before kick-off; anything else is left out
    and counted, with its win rate printed so a selection effect would show."""
    import audit_edge
    L=[]
    for line in open(os.path.join(PT,'legs.jsonl')):
        try: l=json.loads(line)
        except Exception: continue
        if l.get('res') in ('W','L') and l.get('key'): L.append(l)
    F=forecasts(); T=audit_edge.tape_prices({l['key']:l['ko'] for l in L if l.get('ko')})
    rows=[]; out=[]
    for l in L:
        f=F.get(l['key'])
        if f and f.get('odds') and f.get('hp') and not l.get('late'): l['odds'],l['hp'],l['_src']=f['odds'],f['hp'],'forecast log'
        elif l['key'] in T: l['odds'],l['hp'],l['_src']=T[l['key']][0],T[l['key']][1],'tape'
        else: out.append(l); continue
        l['y']=1.0 if l['res']=='W' else 0.0; rows.append(l)
    global UNPRICED
    UNPRICED=dict(n=len(out),won=sum(l['res']=='W' for l in out))
    return rows,len(out)
UNPRICED={}
def forecasts():
    """Our own pre-kick-off probabilities, first entry per leg key wins."""
    F={}
    try:
        for line in open(os.path.join(PT,'forecasts.jsonl')):
            try: f=json.loads(line)
            except Exception: continue
            if f.get('key') and f.get('p') is not None: F.setdefault(f['key'],f)
    except FileNotFoundError: pass
    return F
def score(rows,F=None):
    F=F or {}
    out=dict(n=len(rows))
    if not rows: return out
    hp=lambda l:l['hp']; px=lambda l:min(1/l['odds'],0.999); base=sum(l['y'] for l in rows)/len(rows)
    out['overall']=dict(win=base,house=sum(map(hp,rows))/len(rows),brier_house=brier(rows,hp),brier_price=brier(rows,px),
                        brier_base=brier(rows,lambda l:base),ll_house=logloss(rows,hp),ll_price=logloss(rows,px))
    mine=[l for l in rows if l['key'] in F]
    if mine:
        mp=lambda l:float(F[l['key']]['p'])
        bh=brier(mine,hp); bm=brier(mine,mp)
        out['ours']=dict(n=len(mine),brier_ours=bm,brier_house=bh,skill=1-bm/bh if bh else 0.0,ll_ours=logloss(mine,mp),ll_house=logloss(mine,hp))
    days=sorted({l['posted'] for l in rows}); mid=days[len(days)//2]
    out['bands']={}; todo=[]
    for lo,hi,name in BANDS:
        S=[l for l in rows if lo<=l['odds']<hi]
        if len(S)>=20: todo.append((name,S))
    bar=max(T_MIN,t_bar(len(todo))); out['tests']=len(todo); out['t_bar']=bar
    for name,S in todo:
        n=len(S)
        edge,se,k=clustered(S,lambda l:l['y']-l['hp'])
        roi,rse,_=clustered(S,lambda l:(l['odds'] if l['y'] else 0)-1)
        need=sum(1/l['odds']-l['hp'] for l in S)/n                      # edge needed to break even = margin in the price
        net,nse,_=clustered(S,lambda l:l['y']-1/l['odds'])               # outcome minus price: the skill test
        sd=math.sqrt(sum((l['y']-1/l['odds']-net)**2 for l in S)/n) or 1e-9
        deff=max(1.0,(nse/(sd/math.sqrt(n)))**2) if 0<nse<9 else 1.0
        A=[l for l in S if l['posted']<mid]; B=[l for l in S if l['posted']>=mid]
        h=[(sum(l['y']-l['hp'] for l in X)/len(X) if X else 0.0) for X in (A,B)]
        v=verdict(edge,se,need,h[0],h[1],bar); sh=shrink(edge,n,k)
        o_=sum(l['odds'] for l in S)/n; hp_=sum(l['hp'] for l in S)/n
        full=kelly(min(hp_+sh,0.999),o_); stake=min(KELLY_FRAC*full,STAKE_CAP) if v=='PROVEN' else min(KELLY_FRAC*full,LEAD_STAKE) if v=='LEAD' else 0.0
        C=[l for l in S if l.get('close_odds')]
        clv=clustered(C,lambda l:1/l['close_odds']-1/l['odds']) if len(C)>=20 else None
        t=net/nse if 0<nse<9 else 0.0
        level=1+(roi>0)+(roi>0 and t>=bar)+(roi>0 and t>=bar and h[1]>need and bool(clv) and clv[0]>0)
        out['bands'][name]=dict(n=n,days=k,win=sum(l['y'] for l in S)/n,house=hp_,odds=o_,edge=edge,se=se,need=need,shrunk=sh,roi=roi,roi_se=rse,
                                early=h[0],late=h[1],verdict=v,net=net,t=t,needed=legs_needed(net,sd,deff),kelly=full,stake=stake,level=level,
                                clv=(dict(n=len(C),mean=clv[0],t=clv[0]/clv[1] if clv[1] and clv[1]<9 else 0.0) if clv else dict(n=len(C))))
    stake=lambda l:out['bands'].get(band(l['odds']),{}).get('stake',0.0)
    out['sim']={'singles at the stakes in section 3':simulate(rows,stake),'singles, flat 1% on every leg under 2.20':simulate(rows,lambda l:0.01 if l['odds']<2.2 else 0.0)}
    out['calibration']=[]
    for i in range(10):
        S=[l for l in rows if i/10<=l['hp']<(i+1)/10]
        if len(S)<20: continue
        w=sum(l['y'] for l in S); n=len(S); pm=(w+2)/(n+4)               # Beta(2,2) posterior mean
        e,se,_=clustered(S,lambda l:l['y']-l['hp'])
        out['calibration'].append(dict(bin=f'{i*10}-{i*10+10}%',n=n,said=sum(l['hp'] for l in S)/n,happened=w/n,shrunk=pm,gap=e,se=se))
    return out
def monitor(rows,F):
    """Early warnings. Skill: our last ROLL forecasts against the house on the same legs. CUSUM by posting day on the
    standardised sum of (result - house p): 'up' alarms if our selection starts to beat the house, 'down' if it starts to
    trail it. CUSUM on closing line value per leg, where a closing price was stored."""
    M={}
    mine=sorted((l for l in rows if l['key'] in F),key=lambda l:(l['posted'],l['key']))[-ROLL:]
    if len(mine)>=50:
        f=[float(F[l['key']]['p']) for l in mine]; h=[l['hp'] for l in mine]; y=[l['y'] for l in mine]
        sk=Q.skill(f,h,y); M['skill']=dict(n=len(mine),skill=sk,state='STOP AND REVIEW' if sk<=0 else 'WARNING' if sk<0.02 else 'OK')
    num=collections.defaultdict(float); var=collections.defaultdict(float)
    for l in rows: num[l['posted']]+=l['y']-l['hp']; var[l['posted']]+=l['hp']*(1-l['hp'])
    z=[num[d]/math.sqrt(var[d]) for d in sorted(num) if var[d]>0]
    if len(z)>=20:
        days=sorted(d for d in num if var[d]>0)
        for name,dirn in (('selection beating the house','up'),('selection trailing the house','down')):
            c=Q.cusum(z,0.0,1.0,CUSUM_K,CUSUM_H,dirn)
            M[name]=dict(days=len(z),last=c['last'],peak=c['peak'],alarm=days[c['alarm']] if c['alarm'] is not None else None)
    C=sorted((l for l in rows if l.get('close_odds')),key=lambda l:(l['posted'],l['key']))
    if len(C)>=50:
        x=[1/l['close_odds']-1/l['odds'] for l in C]; m=sum(x)/len(x); sd=math.sqrt(sum((v-m)**2 for v in x)/len(x)) or 1e-9
        c=Q.cusum(x,0.0,sd,0.17,10.0,'up')
        M['prices moving our way (closing line value)']=dict(days=len(C),last=c['last'],peak=c['peak'],alarm=C[c['alarm']]['posted'] if c['alarm'] is not None else None)
    return M
def forward(rows):
    """The out-of-sample test of the frozen rules. Nothing about the result is shown until FORWARD_MIN legs are decided."""
    S=[l for l in rows if l['posted']>=FORWARD_FROM]
    out=dict(since=FORWARD_FROM,n=len(S),need=FORWARD_MIN,open=len(S)>=FORWARD_MIN)
    if out['open']:
        net,se,k=clustered(S,lambda l:l['y']-1/l['odds'])
        out.update(net=net,t=net/se if 0<se<9 else 0.0,days=k,roi=sum((l['odds'] if l['y'] else 0)-1 for l in S)/len(S))
    return out
def tickets():
    """The tickets as they were actually played, as rows the simulator understands (one 'leg' per ticket)."""
    T=[]
    try:
        for line in open(os.path.join(PT,'ticket_ledger.jsonl')):
            try: t=json.loads(line)
            except Exception: continue
            if t.get('status') in ('WON','DEAD') and t.get('ret') is not None and t.get('legs'):
                T.append(dict(posted=t['day'],odds=max(t['ret'],1.0),y=1.0 if t['status']=='WON' else 0.0,legs=t['legs']))
    except FileNotFoundError: pass
    return T
def main():
    rows,bad=load(); F=forecasts(); R=score(rows,F); R['excluded_bad_price']=bad
    T=tickets()
    if R.get('sim') is not None and T:
        R['sim']['the tickets as played, 1% each']=simulate(T,lambda l:0.01)
        R['tickets']=dict(n=len(T),won=sum(t['y'] for t in T),roi=sum((t['odds'] if t['y'] else 0)-1 for t in T)/len(T))
    R['monitor']=monitor(rows,F); R['forward']=forward(rows)
    R['as_of']=f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC'; R['forecasts_logged']=len(F)
    json.dump(json.loads(json.dumps(R).replace('Infinity','null')),open(os.path.join(PT,'scorecard.json'),'w'),indent=1)
    pc=lambda x:f'{100*x:.1f}%'; pp=lambda x:f'{100*x:+.1f}pp'
    md=[f'# Forecast scorecard (auto, {R["as_of"]})','',
        f'Grades the **{R["n"]:,} decided legs** we put on tickets (`legs.jsonl`). {bad:,} more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won {100*UNPRICED.get("won",0)/max(UNPRICED.get("n",1),1):.0f}% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). '
        'Errors are clustered by day: legs of one day win and lose together.','']
    if R['n']:
        o=R['overall']
        md+=['## 1. Forecast quality (lower is better)','','| Forecast | Brier | Log loss |','|---|---|---|',
             f"| House probability | {o['brier_house']:.4f} | {o['ll_house']:.4f} |",f"| Raw price (1/odds, margin left in) | {o['brier_price']:.4f} | {o['ll_price']:.4f} |",
             f"| Always the average win rate ({pc(o['win'])}) | {o['brier_base']:.4f} | |",'']
        if 'ours' in R:
            u=R['ours']
            md+=[f"**Our own logged forecasts** ({u['n']:,} decided): Brier {u['brier_ours']:.4f} against the house's {u['brier_house']:.4f} on the same legs; "
                 f"skill score {u['skill']:+.3f} (above 0 means we beat the house probability).",'']
        else:
            md+=[f'**Our own forecasts:** {len(F):,} logged in `forecasts.jsonl`, none decided yet. Until they settle, only our *selection* is graded (section 2), not our probabilities.','']
        md+=['## 2. Edge against cost, by odds band','',
             'A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). '
             f'"Shrunk" pulls the edge towards zero for small samples (prior worth {PRIOR} legs; a day counts for at most 8).','',
             '| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |','|---|---|---|---|---|---|---|---|---|---|---|']
        for name,b in R['bands'].items():
            md.append(f"| {name} | {b['n']:,} | {b['days']} | {pc(b['win'])} | {pc(b['house'])} | {pp(b['edge'])} ± {100*2*b['se']:.1f} | {pp(b['need'])} | {pp(b['shrunk'])} | "
                      f"{pp(b['early'])} / {pp(b['late'])} | {100*b['roi']:+.1f}% ± {100*2*b['roi_se']:.1f} | {b['verdict']} |")
        md+=['','PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. '
             'NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.','',
             f"## 3. Is it proven, and how should it be staked?",'',
             f"The test is the average of (result − price paid), never the win rate. The bar on t is **{R['t_bar']:.1f}**, not 2: "
             'we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, '
             'allowing for legs of one day moving together.','',
             '| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |','|---|---|---|---|---|---|---|---|']
        for name,b in R['bands'].items():
            c=b['clv']; cl=f"{100*c['mean']:+.2f}pp (t {c['t']:+.1f}, {c['n']} legs)" if 'mean' in c else f"collecting ({c['n']} legs)"
            nd='never at this edge' if b['needed']==math.inf else f"{b['needed']:,.0f}"
            md.append(f"| {name} | {pp(b['net'])} | {b['t']:+.1f} | {nd} / {b['n']:,} | {cl} | {b['level']} | {pc(b['kelly'])} | {pc(b['stake']) if b['stake'] else 'none'} |")
        md+=['',f'Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. '
             f'Stake per single: PROVEN = {KELLY_FRAC:g} × Kelly at the shrunk edge, at most {pc(STAKE_CAP)}; LEAD = at most {pc(LEAD_STAKE)}; otherwise none. At most {pc(DAY_CAP)} of the bankroll on one day. Do not raise stakes below level 3.','',
             '## 4. What to expect (the record replayed 2,000 times, days drawn at random)','',
             '| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |','|---|---|---|---|---|---|---|---|']
        for nm,m in R['sim'].items():
            if m: md.append(f"| {nm} | {m['days']} | {m['median']:.2f}× | {m['p5']:.2f}× | {m['p95']:.2f}× | {pc(m['dd_median'])} | {pc(m['dd_1in20'])} | {pc(m['below_start'])} |")
        if R.get('tickets'):
            k=R['tickets']; md+=['',f"The last row is what really happened: {k['n']} settled tickets, {k['won']:.0f} won, return {100*k['roi']:+.0f}% per unit staked. The first two rows are the same legs, had each been staked alone."]
        md+=['','This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.','',
             '## 5. Calibration of the house probability on the legs we chose','',
             '| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |','|---|---|---|---|---|---|']
        for c in R['calibration']:
            md.append(f"| {c['bin']} | {c['n']:,} | {pc(c['said'])} | {pc(c['happened'])} | {pc(c['shrunk'])} | {pp(c['gap'])} ± {100*2*c['se']:.1f} |")
        md+=['','A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error '
             '(on the whole board the house is calibrated, see LEARNED.md).','']
    if R['n']:
        md+=['## 6. Early warnings','',f'Skill is measured on our last {ROLL} logged forecasts. A CUSUM adds up small daily drifts that the eye misses and alarms when they pass a level; '
             f'set so that it rings about once in 520 days when nothing has changed.','','| Signal | Sample | Now / alarm level | State |','|---|---|---|---|']
        for nm,m in R['monitor'].items():
            if nm=='skill': md.append(f"| Our forecasts against the house (skill score) | {m['n']} legs | {m['skill']:+.3f} / warning below +0.020, stop at 0 | {m['state']} |")
            else:
                lvl=10.0 if 'closing' in nm else CUSUM_H; unit='legs' if 'closing' in nm else 'days'
                md.append(f"| CUSUM: {nm} | {m['days']} {unit} | {m['last']:.1f} (peak {m['peak']:.1f}) / {lvl:g} | {'ALARM first on '+m['alarm'] if m['alarm'] else 'watch' if m['last']>0.7*lvl else 'quiet'} |")
        md+=['','An alarm is a reason to look, not a result: "beating the house" or "prices moving our way" must still pass section 3 before any stake changes.','']
        fw=R['forward']
        md+=['## 7. Forward test of the frozen rules (out of sample)','',
             f"Legs posted from {fw['since']} were chosen under rules fixed before any of them was played. The result stays sealed until {fw['need']} are decided, so it cannot be peeked at or stopped early; a rule change restarts it.",'',
             (f"**Open:** {fw['n']:,} legs over {fw['days']} days, result − price {pp(fw['net'])}, t {fw['t']:+.1f}, singles return {100*fw['roi']:+.1f}%." if fw['open'] else f"**Sealed:** {fw['n']} of {fw['need']} legs decided."),'']
    open(os.path.join(PT,'SCORECARD.md'),'w').write('\n'.join(md)+'\n')
    print('\n'.join(md))
if __name__=='__main__': main()
