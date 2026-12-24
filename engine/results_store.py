# Final results of every fixture on the tape, kept IN THE REPOSITORY (papertrade/results/<kick-off day>.jsonl.gz).
# Until Dec 24 2026 the settled tape (5.5M outcomes) lived only in the nightly job's cache, so no session could analyse
# it and a lost cache meant re-fetching 22,000 matches.  With the prices (papertrade/tape/) and these results, the whole
# graded tape can be rebuilt anywhere with no network:   TAPE_RESULTS=store python3 tape_grade.py all
#   python3 results_store.py export     write/refresh the day files from the Sportradar cache (nightly job)
#   python3 results_store.py count      how many fixtures are stored
# One line per fixture: {"eid":..., "start":..., "r": <what tape_grade.result() returns, or "void">}.
import json,gzip,glob,os,sys,csv,io,datetime as dt,concurrent.futures as cf
HERE=os.path.dirname(os.path.abspath(__file__)); DIR=os.path.join(HERE,'..','papertrade','results')
def day_path(day,folder=None): return os.path.join(folder or DIR,f'{day}.jsonl.gz')
def read_day(path):
    out={}
    try:
        with gzip.open(path,'rt') as f:
            for line in f:
                if line.strip(): x=json.loads(line); out[x['eid']]=x
    except (OSError,EOFError,ValueError): pass
    return out
def write_day(path,rows):
    """Deterministic bytes (sorted, no timestamp in the gzip header), so an unchanged day is an unchanged file."""
    body=''.join(json.dumps(rows[k],sort_keys=True,separators=(',',':'))+'\n' for k in sorted(rows)).encode()
    buf=io.BytesIO()
    with gzip.GzipFile(fileobj=buf,mode='wb',mtime=0) as g: g.write(body)
    new=buf.getvalue()
    if os.path.exists(path) and open(path,'rb').read()==new: return False
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path+'.tmp','wb').write(new); os.replace(path+'.tmp',path); return True
_ALL=None
def lookup(eid,folder=None):
    """Stored result of a fixture: dict, 'void', or None when not stored."""
    global _ALL
    if _ALL is None or folder:
        d={}
        for f in glob.glob(os.path.join(folder or DIR,'*.jsonl.gz')): d.update({k:v['r'] for k,v in read_day(f).items()})
        if folder: return d.get(eid)
        _ALL=d
    return _ALL.get(eid)
def tape_events(files):
    """eid -> kick-off (ms) for every fixture on the tape (streamed: the tape is millions of rows)."""
    ev={}
    for f in files:
        with gzip.open(f,'rt') as g:
            for r in csv.reader(g):
                if len(r)==12 and r[0] not in ev:
                    try: ev[r[0]]=int(float(r[4]))
                    except ValueError: pass
    return ev
def export(result=None,files=None,folder=None,now_ms=None,log=print):
    import time
    if result is None:
        import tape_grade; result=tape_grade._safe_result
    if files is None:
        from tapelib import tape_files; files=tape_files()
    now=now_ms or time.time()*1000; ev={e:s for e,s in tape_events(files).items() if s<now-2*3600e3}
    have={}
    for f in glob.glob(os.path.join(folder or DIR,'*.jsonl.gz')): have.update(read_day(f))
    todo=[e for e in ev if e not in have]            # a stored result is final: finished matches never change
    with cf.ThreadPoolExecutor(12) as ex: got=dict(zip(todo,ex.map(lambda e:result(e,ev[e]),todo)))
    days={}
    for e,x in have.items(): days.setdefault(dt.datetime.fromtimestamp(x['start']/1000,dt.timezone.utc).strftime('%Y-%m-%d'),{})[e]=x
    new=0
    for e,r in got.items():
        if r is None: continue
        new+=1; days.setdefault(dt.datetime.fromtimestamp(ev[e]/1000,dt.timezone.utc).strftime('%Y-%m-%d'),{})[e]=dict(eid=e,start=ev[e],r=r)
    wrote=sum(write_day(day_path(d,folder),rows) for d,rows in days.items())
    tot=sum(len(v) for v in days.values())
    log(f'results: {len(ev)} fixtures played on the tape, {tot} stored ({new} new), {len(ev)-tot} without a result yet, {wrote} day files written')
    return tot,new
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'count'
    if a=='export':
        tot,new=export(); sys.exit(0 if tot else 1)        # nothing stored at all = the cache is gone or Sportradar is down
    print(sum(len(read_day(f)) for f in glob.glob(os.path.join(DIR,'*.jsonl.gz'))),'fixtures stored in',len(glob.glob(os.path.join(DIR,'*.jsonl.gz'))),'day files')
