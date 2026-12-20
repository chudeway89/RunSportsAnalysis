# DAILY PAPER-TRADE RUN (scheduled ~22:50 Africa/Lagos). Run from engine/:  python3 daily.py
# 1 refresh data  2 take the board harvested by the workflow (or harvest it: next 30h)  3 grow Sportradar histories  4 price corners/cards/basketball/baseball
# 5 save papertrade/<date>_snapshot.json  6 grade all past snapshots  7 write papertrade/<date>_picks.md + LOG.md line
import subprocess,json,datetime as dt,glob,os,collections,sys,shlex
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FAIL=[]; T0=dt.datetime.utcnow()
os.makedirs('cache',exist_ok=True); os.makedirs('../papertrade',exist_ok=True)   # fresh checkouts (CI) have no cache/
# The date is fixed ONCE per run (RUN_DATE from the workflow): a run that crossed midnight used to look for a board
# file under the wrong day.  BOARD_FILE = the board the workflow already harvested (tape_harvest.py --board), so the
# SportyBet API is harvested once per run; without it (a session run by hand) this script harvests its own board.
D=os.environ.get('RUN_DATE') or dt.datetime.utcnow().strftime('%Y-%m-%d'); BF=os.environ.get('BOARD_FILE') or f'cache/board_{D}.json'
def run(c,t=1800):
    """Run one step WITHOUT a shell: with shell=True a timeout killed only /bin/sh and left the real program running
    (Dec 2026: an orphaned board.py held the log pipe for 29 minutes and kept calling the API)."""
    print('>>',c,flush=True)
    try:
        if subprocess.run(shlex.split(c),timeout=t).returncode: FAIL.append(c); return False
        return True
    except subprocess.TimeoutExpired: print('TIMEOUT',c,flush=True); FAIL.append('TIMEOUT '+c)
    except OSError as ex: print('CANNOT RUN',c,ex,flush=True); FAIL.append(c)
    return False
def board_ok():
    try: return len(json.load(open(BF)))>0
    except Exception: return False
for f in glob.glob('cache/priced_*.json'): os.remove(f)
run('./fd_fetch.sh')
if not os.environ.get('BOARD_FILE'):
    run(f'python3 board.py 30 --out {BF}',2400)
    if board_ok(): run(f'python3 tape_store.py {BF}')
HAVE=board_ok()
if HAVE:
    run(f'python3 sr_football.py {BF}'); run(f'python3 sr_scores.py {BF}'); run('python3 hoops_sr.py')
    run(f'python3 live_counts.py {BF}'); run(f'python3 live_sr_counts.py {BF}'); run(f'python3 live_sports.py {BF}')
else:
    print('NO BOARD',BF,'- pricing steps skipped',flush=True); FAIL.append('no board (harvest failed): '+BF)
K=['eid','sid','sport','lg','fx','ko','mid','spec','desc','oid','odds','hp','mp','ev','src','line']
snap=[]
for f in glob.glob('cache/priced_*.json'):
    for x in json.load(open(f)):
        if 1.15<=x['odds']<=5: x.setdefault('sport','football'); snap.append({k:(round(x[k],4) if isinstance(x.get(k),float) else x.get(k)) for k in K})
SF=f'../papertrade/{D}_snapshot.json'   # merge with any earlier same-day snapshot so a rerun never drops ungraded outcomes
if os.path.exists(SF):
    seen={(x['eid'],x['oid'],x.get('spec')) for x in snap}
    snap+= [x for x in json.load(open(SF)) if (x['eid'],x['oid'],x.get('spec')) not in seen]
if snap: json.dump(snap,open(SF+'.tmp','w')); os.replace(SF+'.tmp',SF)     # an empty snapshot is a failed run, not a day with no games
run('python3 grade.py')
# shortlist (PAPER ONLY until a market passes the grade criteria): best model-EV leg per event, odds 1.25-2.5
best={}
for x in snap:
    if 1.25<=x['odds']<=2.5 and (x['eid'] not in best or x['ev']>best[x['eid']]['ev']): best[x['eid']]=x
top=sorted(best.values(),key=lambda x:-x['ev'])[:25]
by=collections.Counter((x['sport'],x['mid']) for x in snap)
md=[f'# Paper-trade picks {D} (model EV, NOT staked)','',f'Snapshot: {len(snap)} priced outcomes on {len(set(x["eid"] for x in snap))} events.  By market: '+', '.join(f'{s}/{m}:{n}' for (s,m),n in by.most_common()),'',
    '| KO (UTC) | Fixture | League | Market | Pick | Odds | Model p | House p | EV | Source |','|---|---|---|---|---|---|---|---|---|---|']
md+=[f"| {x['ko']} | {x['fx']} | {x['lg']} | {x['mid']} {x['spec'] or ''} | {x['desc']} | {x['odds']} | {x['mp']:.3f} | {x['hp']:.3f} | {x['ev']:.3f} | {x['src']} |" for x in top]
md+=['','## Grade report (all snapshots to date)','```',open('../papertrade/grade_report.txt').read() if os.path.exists('../papertrade/grade_report.txt') else 'none yet','```']
if snap: open(f'../papertrade/{D}_picks.md','w').write('\n'.join(md)+'\n')
gr=open('../papertrade/grade_report.txt').readline().strip() if os.path.exists('../papertrade/grade_report.txt') else ''
# heartbeat: lets the workflow / any monitor see at a glance whether today's run really did its job.
# ok means: there was a board, it was priced, and NO step failed (before Dec 2026 the failed-step list was ignored).
ok=HAVE and len(snap)>=200 and not FAIL
open('../papertrade/LOG.md','a').write(f'- {D}: snapshot {len(snap)} outcomes / {len(best)} events; {gr}\n' if ok else
    f'- {D}: RUN FAILED ({"; ".join(FAIL)[:200] or "snapshot too small: %d"%len(snap)}); snapshot {len(snap)} outcomes; {gr}\n')
st=dict(date=D,started=f'{T0:%Y-%m-%d %H:%M}',finished=f'{dt.datetime.utcnow():%Y-%m-%d %H:%M}',snapshot_outcomes=len(snap),
        events=len(set(x['eid'] for x in snap)),failed_steps=FAIL,graded_line=gr,ok=ok)
json.dump(st,open('../papertrade/status.json','w'),indent=1)
print('DONE' if ok else 'FAILED',D,len(snap),FAIL)
sys.exit(0 if ok else 1)
