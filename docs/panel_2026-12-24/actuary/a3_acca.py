import sys; sys.path.insert(0,'.')
from common import *
pd.set_option('display.width',250)
d=load(['eid','sport','lg','day','mid','odds','hp','ret','res'])
MAIN={'football':['1','10','11','16','18','29'],'basketball':['219','223','225'],'ice hockey':['406','412','18','16']}
d['main']=False
for s,m in MAIN.items(): d.loc[(d.sport==s)&d.mid.isin(m),'main']=True
CENT={'~1.12':(1.08,1.16),'~1.25':(1.20,1.30),'~1.45':(1.40,1.50),'~1.80':(1.70,1.90),'~2.50':(2.30,2.70),'~4.0':(3.5,4.5)}
TG=[3,10,50,500,5000]
def legstats(x):
    w=(x.res=='W').mean(); v=(x.res=='V').mean(); r=x.ret.mean()
    m,se,N,G=cl(x.ret.values,x.day.values)
    return dict(n=N,r=r,se=se,w=w,v=v,lo=np.log(x.odds).mean(),o=x.odds.mean())
def run(pool,name):
    print('\n=====',name)
    rows=[]
    for c,(a,b) in CENT.items():
        x=pool[(pool.odds>=a)&(pool.odds<b)]; s=legstats(x)
        print('leg %-6s n=%7d  return per leg %.4f (se %.4f)  win %.3f void %.3f  mean odds %.3f'%(c,s['n'],s['r'],s['se'],s['w'],s['v'],s['o']))
        for T in TG:
            n=max(1,int(round(np.log(T)/s['lo'])))
            ev=s['r']**n; lo_=(s['r']-1.96*s['se'])**n; hi_=(s['r']+1.96*s['se'])**n
            pw=s['w']**n   # all legs win (full payout); voids ignored (they shrink payout)
            rows.append(dict(target=T,leg=c,legs=n,payout=np.exp(n*s['lo']),win_pct=100*pw,one_in=1/pw,exp_loss_pct=100*(1-ev),lo=100*(1-hi_),hi=100*(1-lo_),fair_payout=1/pw))
    t=pd.DataFrame(rows)
    for T in TG:
        print('-- target ~%dx'%T); print(t[t.target==T].drop(columns='target').to_string(index=False,float_format=lambda v:'%.1f'%v))
    return t
allm=run(d[d.sport=='football'],'FOOTBALL, ALL MARKETS (random outcome in band)')
mainf=run(d[(d.sport=='football')&d.main],'FOOTBALL, MAIN MARKETS (1X2, DC, DNB, AH, O/U, GG/NG)')
fb=d[(d.sport=='football')&d.main].copy(); fb['t']=fb.lg.astype(str).map(tier(fb.lg.astype(str)))
run(fb[fb.t.isin(['1 top','2 second'])],'FOOTBALL MAIN MARKETS, TOP+SECOND TIER LEAGUES')
run(d[(d.sport=='basketball')&d.main],'BASKETBALL MAIN (ML, handicap, total)')
# Monte-Carlo check on main football: actual random legs from distinct fixtures, any day (independence by construction)
rng=np.random.default_rng(1)
x=fb[(fb.odds>=1.40)&(fb.odds<1.50)]; R=x.ret.values
for n in [3,6,10]:
    idx=rng.integers(0,len(R),(400000,n)); pr=R[idx].prod(1)
    print('MC check ~1.45 legs n=%d: mean return %.4f (formula %.4f), P(return>1.0)=%.4f'%(n,pr.mean(),R.mean()**n,(pr>1).mean()))
