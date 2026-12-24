# Is the "our legs beat the house" figure real?  Re-prices every leg in papertrade/legs.jsonl from the market tape
# (papertrade/tape/: the whole board, stored by the nightly run BEFORE kick-off, independent of our tickets) and compares
# with the ledger's own first-seen price.  The ledger keeps only the DATE a leg was first seen, so a code fetched after
# some of its games had started or finished gave those legs a price that already contained the result:
# winners at e.g. 1.07 / 0.90 pass the scorecard's "clean price" filter, losers at 13.0 / 0.02 are thrown out.
# Usage: python3 audit_edge.py   (about a minute)
import json,gzip,csv,glob,os,math,collections,datetime as dt,sys
HERE=os.path.dirname(os.path.abspath(__file__)); PT=os.path.join(HERE,'..','papertrade')
def load_legs(): return [json.loads(l) for l in open(os.path.join(PT,'legs.jsonl')) if l.strip()]
def tape_prices(keys):
    """key -> (odds, hp, harvest time) for the LAST tape price stored at least 5 minutes before kick-off."""
    out={}
    for f in sorted(glob.glob(os.path.join(PT,'tape','*.csv.gz'))):
        b=os.path.basename(f)
        try: t=dt.datetime.strptime(b[:17],'%Y-%m-%d_%H%M%S').replace(tzinfo=dt.timezone.utc).timestamp()*1000
        except ValueError:
            try: t=dt.datetime.strptime(b[:10],'%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp()*1000+22*3600e3
            except ValueError: continue
        with gzip.open(f,'rt') as g:
            for r in csv.reader(g):
                if len(r)!=12: continue
                k=f'{r[0]}|{r[5]}|{r[7]}|{r[9]}'
                if k in keys and t<keys[k]-300e3:
                    try: out[k]=(float(r[10]),float(r[11]),t)
                    except ValueError: pass
    return out
def stat(rows,price):
    """rows: legs; price(l) -> (odds, hp). Returns n, days, win, house, edge, t, roi, 2se."""
    R=[(l,)+price(l) for l in rows]; n=len(R)
    if n<30: return None
    days=collections.defaultdict(list)
    for x in R: days[x[0]['posted'][:10]].append(x)
    def cl(f):
        m=sum(f(x) for x in R)/n; return m,math.sqrt(sum(sum(f(x)-m for x in v)**2 for v in days.values()))/n
    y=lambda x:float(x[0]['res']=='W'); e,es=cl(lambda x:y(x)-x[2]); r,rs=cl(lambda x:x[1]-1 if y(x) else -1.0)
    return dict(n=n,days=len(days),win=sum(y(x) for x in R)/n,house=sum(x[2] for x in R)/n,edge=e,t=e/es if es else 0,roi=r,roi2se=2*rs)
def fmt(name,s):
    if not s: return f'{name:58} too few'
    return f"{name:58} n {s['n']:5} days {s['days']:3} | won {100*s['win']:5.1f}% house said {100*s['house']:5.1f}% | edge {100*s['edge']:+5.1f}pp t {s['t']:+5.1f} | singles {100*s['roi']:+6.1f}% +-{100*s['roi2se']:.1f}"
def main():
    L=[l for l in load_legs() if l.get('res') in('W','L') and l.get('odds') and l.get('hp')]
    clean=lambda l:0.88<=l['hp']*l['odds']<=1.0 and not l.get('late')
    T=tape_prices({l['key']:l['ko'] for l in L}); own=lambda l:(l['odds'],l['hp']); tp=lambda l:T[l['key']][:2]
    A=[l for l in L if l['key'] in T]; print(f'{len(L)} decided legs; {sum(clean(l) for l in L)} pass the scorecard filter; {len(A)} have an independent pre-kick-off tape price')
    print(fmt('1 scorecard as published: clean legs, ledger price',stat([l for l in L if clean(l)],own)))
    print(fmt('2 same legs, only those on the tape, ledger price',stat([l for l in A if clean(l)],own)))
    print(fmt('3 same legs, TAPE price (independent, pre-kick-off)',stat([l for l in A if clean(l)],tp)))
    print(fmt('4 ALL legs on the tape, TAPE price (no filter)',stat(A,tp)))
    print(fmt('5 legs the filter threw out, TAPE price',stat([l for l in A if not clean(l)],tp)))
    mv=[l for l in A if clean(l) and abs(l['hp']-T[l['key']][1])>0.08]; print(fmt('6 clean legs whose ledger p is 8pp+ away from the tape',stat(mv,tp)),'| ledger p higher on',sum(l['hp']>T[l['key']][1] for l in mv))
    for b,(lo,hi) in (('<1.30',(1,1.3)),('1.30-1.59',(1.3,1.6)),('1.60-2.19',(1.6,2.2)),('2.20+',(2.2,99))): print(fmt(f'  all legs, tape odds {b}',stat([l for l in A if lo<=T[l['key']][0]<hi],tp)))
    for m in ('2026-10','2026-11','2026-12'): print(fmt(f'  all legs, tape price, {m}',stat([l for l in A if l['posted'].startswith(m)],tp)))
    return L,T,A
if __name__=='__main__': main()
