# Fails (exit 1) when the newest non-empty file in papertrade/tape/ is older than MAX_H hours (default 36).
# The tape is what everything learns from; from Dec 3 to Dec 20 2026 nothing was added to it and every check was green.
# Usage: python3 tape_fresh.py [MAX_H]
import datetime as dt,glob,os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__))
def newest(folder,now=None):
    """-> (hours since the newest non-empty tape file, its name) or (None, None).  Age is read from the file NAME
    (<date>_<HHMMSS>_<who>.csv.gz), because a fresh checkout gives every file the same modification time."""
    best=None
    for f in glob.glob(os.path.join(folder,'*.csv.gz')):
        m=re.match(r'(\d{4}-\d{2}-\d{2})_(\d{6})_',os.path.basename(f))
        if not m or os.path.getsize(f)<100: continue
        t=dt.datetime.strptime(m.group(1)+m.group(2),'%Y-%m-%d%H%M%S')
        if best is None or t>best[0]: best=(t,os.path.basename(f))
    if best is None: return None,None
    now=now or dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    return (now-best[0]).total_seconds()/3600,best[1]
if __name__=='__main__':
    mx=float(sys.argv[1]) if len(sys.argv)>1 else 36
    h,f=newest(os.path.join(HERE,'..','papertrade','tape'))
    if h is None: sys.exit('tape_fresh: no tape file at all')
    print(f'newest tape file {f}, {h:.1f} h old (limit {mx:g} h)')
    if h>mx: sys.exit(f'tape_fresh: STALE - no new prices stored for {h:.0f} hours (newest {f})')
