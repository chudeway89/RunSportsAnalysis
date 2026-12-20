# Unfiltered market tape harvest: every TEAM sport SportyBet lists (user directive Nov 8; individual sports and esports
# excluded), EVERY fixture (women's/youth/reserves included), every score-settleable market, for the next HOURS hours.
# No selection of any kind -> this is what the model learns the market from.
# Writes cache/tapeboard_<UTCdate>.json (or --out), optionally the daily.py slice (--board), and appends the new prices
# to papertrade/tape/ via tape_store.py.
# Usage: python3 tape_harvest.py [HOURS=30] [--out FILE] [--board FILE] [--budget SECONDS]
# Exit status 1 when the harvest is empty or incomplete (harvest.verdict): a run that got nothing is a FAILED run.
# The harvesting itself is in harvest.py (one paced request at a time; see the note there on the Dec 2026 rate limit).
import datetime,os,subprocess,sys
import harvest
def main(argv):
    a=list(argv); out=None
    for flag in ('--out','--board'):               # an empty value (unset variable in the workflow) = flag not given
        while flag in a and (a.index(flag)+1>=len(a) or not a[a.index(flag)+1].strip()): i=a.index(flag); del a[i:i+2]
    if '--out' in a: out=a[a.index('--out')+1]
    else:
        out=os.path.join('cache','tapeboard_%s.json'%datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'))
        a+=['--out',out]
    rc=harvest.main(a)
    if os.path.exists(out):                       # partial data is still stored; the exit status says it was partial
        r=subprocess.run([sys.executable,'tape_store.py',out])
        rc=rc or r.returncode
    else: print('tape_harvest: nothing harvested, nothing stored',file=sys.stderr)
    return rc
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
