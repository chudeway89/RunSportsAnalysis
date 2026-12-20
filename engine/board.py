# Harvest the SportyBet pre-match board (football/basketball/baseball, no women/youth/reserve/simulated) for the next
# HOURS hours with every score-settleable market.  Session tool (daypack.sh); the scheduled run gets its board from
# tape_harvest.py --board so the API is harvested once per run.
# Usage: python3 board.py [HOURS=30] [--out cache/board_<UTCdate>.json]
# Since Dec 2026 this goes through harvest.py (sportList + pcEvents, one request at a time): the old page-by-page
# listing plus one request per fixture is rate limited by SportyBet and returned nothing.
import datetime,os,sys,time
import harvest
def main(argv):
    a=list(argv); out=None
    if '--out' in a: i=a.index('--out'); out=a[i+1]; del a[i:i+2]
    hours=float(a[0]) if a else 30
    out=out or os.path.join('cache','board_%s.json'%datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'))
    if os.path.exists(out): os.remove(out)
    now=time.time()*1000
    try: events,S=harvest.harvest(hours,sports=list(harvest.BOARD_SPORTS),now_ms=now)
    except harvest.sporty.FetchFailed as ex: print('board: FAILED:',ex,file=sys.stderr); return 1
    R=harvest.board_view(events,now)
    for e in R: e.pop('size',None)
    why=harvest.verdict(S,min_events=5)
    if R: harvest.write_json(out,R)
    print(out,len(R),'events',sum(len(r['mk']) for r in R),'outcomes')
    if why: print('board: FAILED:',why,file=sys.stderr); return 1
    return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
