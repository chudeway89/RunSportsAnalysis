import sys; sys.path.insert(0,'.')
from common import *
from scipy import stats
d=load(['eid','sport','lg','day','mid','spec','desc','odds','hp','ret','res'])
d=d[d.res!='V'].copy(); d['w']=(d.res=='W').astype(float); d['spec']=d.spec.astype(str); d['desc']=d.desc.astype(str)
# ---- cost per unit of multiplier (ln odds), main markets
print('== cost per unit of ln(odds): -ln(return per leg)/mean ln(odds)   [voids excluded here]')
MAIN={'football':['1','10','11','16','18','29'],'basketball':['219','223','225']}
for s,m in MAIN.items():
    x=d[(d.sport==s)&d.mid.isin(m)]
    for a,b in [(1.05,1.15),(1.15,1.30),(1.30,1.60),(1.60,2.20),(2.20,3.0),(3.0,4.0),(4.0,6.0),(6,10)]:
        y=x[(x.odds>=a)&(x.odds<b)]; mm,se,N,G=cl(y.ret.values,y.day.values); lo=np.log(y.odds).mean()
        print('%-10s %.2f-%.2f n=%6d ret/leg %.4f (se %.4f)  cost per ln-unit %.3f  [%.3f, %.3f]  => loss on a 10x built only of these: %.0f%%'%(s,a,b,N,mm,se,-np.log(mm)/lo,-np.log(mm+1.96*se)/lo,-np.log(mm-1.96*se)/lo,100*(1-mm**(np.log(10)/lo))))
# ---- pools: one outcome per fixture
fb=d[d.sport=='football']
x1=fb[fb.mid=='1']; fav=x1.loc[x1.groupby('eid',observed=True).odds.idxmin()]
ou=fb[fb.mid=='18']
pools={
 'FB 1X2 favourite, odds 1.20-2.00':fav[(fav.odds>=1.2)&(fav.odds<2.0)],
 'FB 1X2 favourite, any odds':fav,
 'FB home win (any price)':x1[x1.desc=='Home'],
 'FB draw':x1[x1.desc=='Draw'],
 'FB Over 2.5':ou[(ou.spec=='total=2.5')&ou.desc.str.startswith('Over')],
 'FB Over 1.5':ou[(ou.spec=='total=1.5')&ou.desc.str.startswith('Over')],
 'FB Under 3.5':ou[(ou.spec=='total=3.5')&ou.desc.str.startswith('Under')],
 'FB GG (both score)':fb[(fb.mid=='29')&(fb.desc.str.lower().isin(['yes','gg']))],
}
bk=d[(d.sport=='basketball')&(d.mid=='219')]; pools['BB moneyline favourite']=bk.loc[bk.groupby('eid',observed=True).odds.idxmin()]
bo=d[(d.sport=='basketball')&(d.mid=='225')&d.desc.str.startswith('Over')]
pools['BB Over (line nearest evens)']=bo.loc[(bo.odds-1.85).abs().groupby(bo.eid,observed=True).idxmin()]
def esym(p,n):
    e=np.zeros(n+1); e[0]=1.0
    for q in p:
        e[1:]=e[1:]+q*e[:-1].copy()
    return e[n]
from math import comb, lgamma
def lc(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
rng=np.random.default_rng(7)
res={}
print('\n== day-level clustering. phi = mean squared day z-score (1.0 = independent). tau = sd of the common daily shift in win probability')
for nm,x in pools.items():
    x=x.drop_duplicates('eid')
    # recalibrate hp by a constant logit shift so overall mean matches (isolate correlation from bias)
    g=x.groupby('day')
    R=g.apply(lambda y:(y.w-y.hp).sum()); V=g.apply(lambda y:(y.hp*(1-y.hp)).sum()); n=g.size()
    bias=(x.w-x.hp).mean()
    R2=R-bias*n
    keep=n>=8
    z2=(R2[keep]**2/V[keep]); phi=z2.mean(); D=keep.sum(); pchi=stats.chi2.sf(z2.sum(),D-1)
    tau2=((R2[keep]**2-V[keep]).sum())/((n[keep]*(n[keep]-1)).sum())
    # bootstrap over days for tau2
    idx=np.where(keep)[0]; a=(R2[keep]**2-V[keep]).values; b=(n[keep]*(n[keep]-1)).values
    bs=[a[i].sum()/b[i].sum() for i in (rng.integers(0,len(a),len(a)) for _ in range(2000))]
    lo,hi=np.percentile(bs,[2.5,97.5])
    sg=lambda v: np.sign(v)*np.sqrt(abs(v))
    print('%-34s fixtures=%5d days=%2d win=%.3f hp=%.3f | phi=%.2f (chi2 p=%.3f) tau=%+.3f  95%% [%+.3f, %+.3f]'%(nm,len(x),D,x.w.mean(),x.hp.mean(),phi,pchi,sg(tau2),sg(lo),sg(hi)))
    res[nm]=(x,tau2,lo,hi)
# ---- exact effect on accas: for each day, P(random n same-day legs all win) = C(k,n)/C(N,n) vs independence e_n(hp_adj)/C(N,n)
print('\n== same-day accas of n legs drawn at random from the pool: actual chance all win vs chance if independent (hp recalibrated to pool mean); bootstrap over days')
for nm in ['FB 1X2 favourite, odds 1.20-2.00','FB Over 1.5','FB Over 2.5','FB Under 3.5','BB moneyline favourite']:
    x,tau2,lo,hi=res[nm]; x=x.assign(hpa=np.clip(x.hp+(x.w-x.hp).mean(),0.001,0.999))
    for n in [5,12]:
        A=[];E=[];W=[]
        for dy,y in x.groupby('day'):
            N=len(y); k=int(y.w.sum())
            if N<max(n,15): continue
            lcn=lc(N,n)
            A.append(np.exp(lc(k,n)-lcn) if k>=n else 0.0); E.append(esym(y.hpa.values,n)/np.exp(lcn)); W.append(1.0)
        A=np.array(A);E=np.array(E)
        ratio=A.mean()/E.mean()
        bs=[]
        for _ in range(3000):
            i=rng.integers(0,len(A),len(A)); bs.append(A[i].mean()/E[i].mean())
        l,h=np.percentile(bs,[2.5,97.5])
        p=x.w.mean(); approx=1+comb(n,2)*tau2/p**2
        print('%-34s n=%2d days=%2d  actual %.4f%% (1 in %.0f)  independent %.4f%% (1 in %.0f)  ratio %.2f [%.2f, %.2f]   (formula from tau: %.2f)'%(nm,n,len(A),100*A.mean(),1/A.mean(),100*E.mean(),1/E.mean(),ratio,l,h,approx))
# ---- do favourites and overs move together across days?
def dayres(x): 
    g=x.groupby('day'); return (g.apply(lambda y:(y.w-y.hp).sum())/np.sqrt(g.apply(lambda y:(y.hp*(1-y.hp)).sum())))
a=dayres(res['FB 1X2 favourite, any odds'][0]); b=dayres(res['FB Over 2.5'][0]); c=dayres(res['FB Over 1.5'][0])
j=pd.concat([a,b,c],axis=1).dropna(); print('\ncorr of day z-scores: favourites v over2.5 = %.2f, over1.5 v over2.5 = %.2f (days=%d)'%(j[0].corr(j[1]),j[2].corr(j[1]),len(j)))
# ---- league-day clustering (same league, same day)
x=res['FB Over 2.5'][0].copy(); x['ld']=x.day+x.lg.astype(str)
for nm in ['FB Over 2.5','FB 1X2 favourite, any odds']:
    x=res[nm][0].copy(); x['ld']=x.day+'|'+x.lg.astype(str); bias=(x.w-x.hp).mean()
    g=x.groupby('ld'); R=g.apply(lambda y:(y.w-y.hp-bias).sum()); V=g.apply(lambda y:(y.hp*(1-y.hp)).sum()); n=g.size(); k=n>=4
    tau2=((R[k]**2-V[k]).sum())/((n[k]*(n[k]-1)).sum())
    print('league-day clustering %-28s groups=%d  phi=%.2f  tau=%+.3f'%(nm,k.sum(),(R[k]**2/V[k]).mean(),np.sign(tau2)*np.sqrt(abs(tau2))))
