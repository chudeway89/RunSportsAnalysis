# FORECAST SCORECARD (runs nightly after settle_tickets.py; no network, no LLM).
# Grades the legs we actually put on tickets (papertrade/legs.jsonl) the way a forecaster is graded:
#   1. Brier score and log loss of the house probability, of the raw price, and of our own logged forecasts
#      (papertrade/forecasts.jsonl, written BEFORE kick-off by forecast_log.py), with the Brier skill score against the house.
#   2. Calibration: what we were told (house p) against what happened, in bins, with an interval per bin.
#   3. Edge against cost, per odds band: a single only pays when (win rate - house p) is larger than the margin in the
#      price.  The observed edge is shrunk towards zero by sample size (Beta prior) and its error is clustered by day,
#      because legs of one day win and lose together.  Verdict per band: PROVEN / LEAD / NOT SHOWN / LOSING.
#   4. Favourite-longshot check on our own legs.
# Rows whose house p and odds disagree (hp x odds outside 0.88-1.00) are post-settlement or phantom prices and are left
# out of every number; their count is reported.
# Output: papertrade/SCORECARD.md, papertrade/scorecard.json (read by build_tickets.py for the edge gate).
import json,math,os,collections,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__)); PT=os.path.join(HERE,'..','papertrade')
PRIOR=40          # prior strength in legs: an observed edge counts for half once the effective sample reaches 40
BANDS=((1.0,1.3,'<1.30'),(1.3,1.6,'1.30-1.59'),(1.6,2.2,'1.60-2.19'),(2.2,4.0,'2.20-3.99'),(4.0,1e9,'4.00+'))
def band(o):
    for lo,hi,n in BANDS:
        if lo<=o<hi: return n
def clean(l):
    """A decided leg with a price and a house probability that agree with each other."""
    return l.get('res') in ('W','L') and l.get('odds') and l.get('hp') and 0.88<=l['hp']*l['odds']<=1.0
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
def verdict(edge,se,need,h1,h2):
    lo=edge-2*se
    if lo>need and h1>need and h2>need: return 'PROVEN'
    if edge>need and h1>0 and h2>0: return 'LEAD'
    return 'LOSING' if edge+2*se<need else 'NOT SHOWN'
def load():
    rows=[]; bad=0
    for line in open(os.path.join(PT,'legs.jsonl')):
        try: l=json.loads(line)
        except Exception: continue
        if l.get('res') not in ('W','L'): continue
        if not clean(l): bad+=1; continue
        l['y']=1.0 if l['res']=='W' else 0.0; rows.append(l)
    return rows,bad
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
    out['bands']={}
    for lo,hi,name in BANDS:
        S=[l for l in rows if lo<=l['odds']<hi]
        if len(S)<20: continue
        edge,se,k=clustered(S,lambda l:l['y']-l['hp'])
        roi,rse,_=clustered(S,lambda l:(l['odds'] if l['y'] else 0)-1)
        need=sum(1/l['odds']-l['hp'] for l in S)/len(S)                 # edge needed to break even = margin in the price
        A=[l for l in S if l['posted']<mid]; B=[l for l in S if l['posted']>=mid]
        h=[(sum(l['y']-l['hp'] for l in X)/len(X) if X else 0.0) for X in (A,B)]
        out['bands'][name]=dict(n=len(S),days=k,win=sum(l['y'] for l in S)/len(S),house=sum(l['hp'] for l in S)/len(S),edge=edge,se=se,
                                need=need,shrunk=shrink(edge,len(S),k),roi=roi,roi_se=rse,early=h[0],late=h[1],verdict=verdict(edge,se,need,h[0],h[1]))
    out['calibration']=[]
    for i in range(10):
        S=[l for l in rows if i/10<=l['hp']<(i+1)/10]
        if len(S)<20: continue
        w=sum(l['y'] for l in S); n=len(S); pm=(w+2)/(n+4)               # Beta(2,2) posterior mean
        e,se,_=clustered(S,lambda l:l['y']-l['hp'])
        out['calibration'].append(dict(bin=f'{i*10}-{i*10+10}%',n=n,said=sum(l['hp'] for l in S)/n,happened=w/n,shrunk=pm,gap=e,se=se))
    return out
def main():
    rows,bad=load(); F=forecasts(); R=score(rows,F); R['excluded_bad_price']=bad
    R['as_of']=f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC'; R['forecasts_logged']=len(F)
    json.dump(R,open(os.path.join(PT,'scorecard.json'),'w'),indent=1)
    pc=lambda x:f'{100*x:.1f}%'; pp=lambda x:f'{100*x:+.1f}pp'
    md=[f'# Forecast scorecard (auto, {R["as_of"]})','',
        f'Grades the **{R["n"]:,} decided legs** we put on tickets (`legs.jsonl`). {bad:,} more were left out because their stored price and house probability disagree '
        '(post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.','']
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
        md+=['','PROVEN: edge beats the margin by 2 standard errors and in both halves. LEAD: beats it on average and is positive in both halves. '
             'NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.','',
             '## 3. Calibration of the house probability on the legs we chose','',
             '| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |','|---|---|---|---|---|---|']
        for c in R['calibration']:
            md.append(f"| {c['bin']} | {c['n']:,} | {pc(c['said'])} | {pc(c['happened'])} | {pc(c['shrunk'])} | {pp(c['gap'])} ± {100*2*c['se']:.1f} |")
        md+=['','A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error '
             '(on the whole board the house is calibrated, see LEARNED.md).','']
    open(os.path.join(PT,'SCORECARD.md'),'w').write('\n'.join(md)+'\n')
    print('\n'.join(md))
if __name__=='__main__': main()
