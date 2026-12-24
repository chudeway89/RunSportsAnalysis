# analyse.py: who is right when the bookmaker's derivative-market probability (hp) disagrees with the
# model built from its own 1X2 + O/U2.5 (pm)?  Per family: size of disagreement, regression, betting test.
import pandas as pd, numpy as np
from scipy import stats
pd.set_option('display.width',260,'display.max_rows',400,'display.max_colwidth',40)
R=pd.read_parquet('rows.parquet')
R['d']=R.pm-R.hp; R['dec']=R.res.isin(['W','L']); R['y']=(R.res=='W').astype(float)
R=R[(R.hp>0.02)&(R.hp<0.98)]
def clus(x,g):  # mean and cluster-robust SE
    x=np.asarray(x,float); n=len(x)
    if n==0: return np.nan,np.nan,0
    m=x.mean(); s=pd.Series(x-m).groupby(np.asarray(g)).sum(); G=len(s)
    return m,(np.sqrt((s**2).sum())/n)*np.sqrt(G/max(G-1,1)),G
def reg(df):  # (y-hp) = a + b*(pm-hp), cluster by fixture
    x=df.d.values; e=df.y.values-df.hp.values; X=np.c_[np.ones(len(x)),x]
    XtXi=np.linalg.inv(X.T@X); beta=XtXi@X.T@e; u=e-X@beta
    S=pd.DataFrame(X*u[:,None]).groupby(df.eid.values).sum().values
    V=XtXi@(S.T@S)@XtXi; return beta[1],np.sqrt(V[1,1])
rows=[]
for fam,g in R.groupby('fam'):
    dd=g[g.dec]; te=dd[~dd.train]
    b,se=reg(dd); bt,set_=reg(te) if len(te)>500 else (np.nan,np.nan)
    o={'fam':fam,'n':len(g),'fix':g.eid.nunique(),'mean_d':g.d.mean(),'sd_d':g.d.std(),'sh3':(g.d.abs()>=.03).mean(),'sh5':(g.d.abs()>=.05).mean(),
       'b_all':b,'se':se,'b_test':bt,'se_t':set_,'margin':1-(g.odds*g.hp).mean(),'ret':g.ret.mean()-1}
    for thr in (0.03,0.05):
        for nm,sub in (('tr',g[g.train&(g.d>=thr)]),('te',g[~g.train&(g.d>=thr)])):
            m,s,G=clus(sub.ret.values-1,sub.eid.values); o[f'r{int(thr*100)}{nm}']=m; o[f's{int(thr*100)}{nm}']=s; o[f'n{int(thr*100)}{nm}']=len(sub)
    rows.append(o)
S=pd.DataFrame(rows).set_index('fam')
print('=== A. Disagreement between house hp and model-from-main-markets, per family (%d families) ==='%len(S))
print((S[['n','fix','mean_d','sd_d','sh3','sh5','margin','ret']]).round(4).sort_values('sd_d').to_string())
print('\n=== B. Regression (win-hp) on (model-hp): b=0 house right, b=1 model right; clustered by fixture ===')
S['t_all']=S.b_all/S.se; S['t_test']=S.b_test/S.se_t
print(S[['b_all','se','t_all','b_test','se_t','t_test']].round(3).sort_values('t_test',ascending=False).to_string())
print('\n=== C. Bet the side the model prefers by >=3pp / >=5pp, actual odds: return per unit, train then TEST ===')
for thr in ('3','5'):
    S['t'+thr]=S['r'+thr+'te']/S['s'+thr+'te']
    c=[f'n{thr}tr',f'r{thr}tr',f'n{thr}te',f'r{thr}te',f's{thr}te','t'+thr]
    print(S[c].round(3).sort_values('t'+thr,ascending=False).to_string())
# multiple testing on B (test-period slope >0) and C (test return >0)
def bh(p,q=0.05):
    p=np.asarray(p); ok=~np.isnan(p); idx=np.where(ok)[0]; o=idx[np.argsort(p[ok])]; m=len(o)
    k=0
    for i,j in enumerate(o,1):
        if p[j]<=q*i/m: k=i
    return m,[S.index[j] for j in o[:k]]
pB=1-stats.norm.cdf(S.t_test.values); print('\nB: tests',*bh(pB),'| Bonferroni z needed %.2f'%stats.norm.ppf(1-0.05/len(S)))
for thr in ('3','5'):
    t=S['t'+thr].where(S[f'n{thr}te']>=200); print('C thr',thr,': tests',*bh(1-stats.norm.cdf(t.values)))
# pooled
dd=R[R.dec]
for nm,sub in (('all',dd),('train',dd[dd.train]),('test',dd[~dd.train])):
    b,se=reg(sub); print(f'pooled slope {nm}: b={b:.3f} se={se:.3f} n={len(sub)} fixtures={sub.eid.nunique()}')
for thr in (0.03,0.05,0.08):
    for nm,sub in (('train',R[R.train&(R.d>=thr)]),('test',R[~R.train&(R.d>=thr)])):
        m,s,G=clus(sub.ret.values-1,sub.eid.values); md,sd_,Gd=clus(sub.ret.values-1,sub.day.values)
        m2,s2,_=clus((sub.y-sub.hp)[sub.dec].values,sub.eid[sub.dec].values)
        print(f'pooled bet model-preferred d>={thr}: {nm} n={len(sub)} fix={G} days={Gd} return {m:+.4f} se_fix {s:.4f} se_day {sd_:.4f} | win-hp {m2:+.4f} se {s2:.4f} | mean hp {sub.hp.mean():.3f} mean odds {sub.odds.mean():.2f}')
    for nm,sub in (('test, house-preferred side (d<=-thr)',R[~R.train&(R.d<=-thr)]),):
        m,s,G=clus(sub.ret.values-1,sub.eid.values); print(f'   {nm} n={len(sub)} return {m:+.4f} se {s:.4f} mean hp {sub.hp.mean():.3f}')
# control: is the "edge" just favourite-longshot bias? compare with all rows at same hp band
R['band']=pd.cut(R.hp,[0,.1,.2,.35,.5,.65,.8,1])
te=R[~R.train]
print('\nTEST period by hp band: all rows v model-preferred (d>=.03) v house-preferred (d<=-.03)')
print(pd.DataFrame({'all':te.groupby('band',observed=True).ret.mean()-1,'n_all':te.groupby('band',observed=True).size(),
 'model_pref':te[te.d>=.03].groupby('band',observed=True).ret.mean()-1,'n_mp':te[te.d>=.03].groupby('band',observed=True).size(),
 'house_pref':te[te.d<=-.03].groupby('band',observed=True).ret.mean()-1,'n_hp':te[te.d<=-.03].groupby('band',observed=True).size()}).round(4))
S.to_csv('family_table.csv')
