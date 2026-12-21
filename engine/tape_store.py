# Keep the FULL board harvest (every fixture, every score-settleable market) as a compact, committed tape:
#   papertrade/tape/<date>.csv.gz   columns: eid,sport,lg,fx,start,mid,mdesc,spec,desc,oid,odds,hp
# Player props (8002xx/77x) are dropped (not settleable from the score). Usage: python3 tape_store.py cache/board_<date>.json
import json,sys,os,gzip,csv,re
f=sys.argv[1]; d=re.search(r'(\d{4}-\d{2}-\d{2})',f); d=d[1] if d else os.path.basename(f)[6:-5]
os.makedirs('../papertrade/tape',exist_ok=True)
# One NEW file per run (date_HHMMSS_writer). Tape files are never modified after they are written, so two writers
# (the CI run and a session) can never collide on the same binary file again (Nov 8 CI failure).
import time
who='ci' if os.environ.get('GITHUB_ACTIONS') else 'session'
# Date and time both come from the clock at writing: the date used to come from the board's file name, so a run that
# crossed midnight wrote e.g. 2026-12-20_000428 at 00:04 on Dec 21 and sorted a day too early.
out=f"../papertrade/tape/{time.strftime('%Y-%m-%d_%H%M%S',time.gmtime())}_{who}.csv.gz"
ev=json.load(open(f)); ev=ev if isinstance(ev,list) else ev.get('events',[])
SKIP=re.compile(r'^(8002\d\d|80009\d|77\d|900[0-9]{3})$')
KEEP_900={'900036','900037','900038','900052','900029','900030','900031','900032','900300','900301'}
seen=set(); n=0
import datetime as _dt
from tapelib import tape_files,file_date
# Keep only the EARLIEST price of each outcome. A fixture is listed at most ~2 days before kick-off, so only tape
# files from the last 5 days can hold the same outcome; reading the whole tape on every run grew without bound.
_lo=(_dt.datetime.utcnow().date()-_dt.timedelta(days=5)).isoformat()
for old in tape_files():
    if file_date(old)<_lo: continue
    try:
        with gzip.open(old,'rt') as g:
            for r in csv.reader(g): seen.add((r[0],r[5],r[7],r[9]))
    except Exception as ex: print('tape_store: unreadable',old,ex)
rows=[]
for e in ev:
    for o in e.get('mk',[]):
        m=o['mid']
        if SKIP.match(m) and m not in KEEP_900: continue
        k=(e['eid'],m,o.get('spec') or '',o['oid'])
        if k in seen or not o.get('odds'): continue
        seen.add(k); n+=1
        rows.append([e['eid'],e['sport'],e.get('lg'),e.get('fx'),e.get('start'),m,o.get('mdesc'),o.get('spec') or '',o['desc'],o['oid'],o['odds'],o.get('p')])
if rows:
    with gzip.open(out,'wt',newline='') as g: csv.writer(g).writerows(rows)
print('tape',out if rows else '(nothing new)','+',n,'outcomes')
