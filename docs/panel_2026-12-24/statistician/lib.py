import pandas as pd, numpy as np
from scipy import stats
D='/tmp/claude-0/s/784170686283/scratchpad/panel/statistician/'
def load(cols=None): return pd.read_parquet(D+'features.parquet',columns=cols)
def cl(x,keys,cluster='ei'):
    """clustered ratio-estimator stats per slice. x needs ret, win, hp, void + keys + cluster. returns n, G, roi, se, d (win-hp, voids excluded), dse"""
    x=x.assign(pnl=x.ret-1, nv=1-x.void, dd=(x.win-x.hp)*(1-x.void))
    g=x.groupby(keys+[cluster],observed=True).agg(s=('pnl','sum'),n=('pnl','size'),d=('dd','sum'),nv=('nv','sum')).reset_index()
    G=g.groupby(keys,observed=True)
    t=G.agg(S=('s','sum'),n=('n','sum'),Dd=('d','sum'),nv=('nv','sum'),G=('s','size')).reset_index()
    g=g.merge(t,on=keys)
    g['e']=(g.s-g.S/g.n_y*g.n_x)**2 if 'n_x' in g else 0
    g['e2']=(g.d-g.Dd/g.nv_y.clip(lower=1)*g.nv_x)**2
    v=g.groupby(keys,observed=True).agg(e=('e','sum'),e2=('e2','sum')).reset_index()
    t=t.merge(v,on=keys); c=np.sqrt(t.G/(t.G-1).clip(lower=1))
    t['roi']=t.S/t.n; t['se']=np.sqrt(t.e)/t.n*c; t['t']=t.roi/t.se
    t['d']=t.Dd/t.nv.clip(lower=1); t['dse']=np.sqrt(t.e2)/t.nv.clip(lower=1)*c; t['dt']=t.d/t.dse
    return t[keys+['n','G','roi','se','t','d','dse','dt']]
def one(x,cluster='ei'):
    x=x.assign(_k=1); return cl(x,['_k'],cluster).iloc[0]
def both(x):
    a=one(x,'ei'); b=one(x,'di')
    return dict(n=int(a.n),fx=int(a.G),days=int(b.G),roi=a.roi,se=max(a.se,b.se),d=a.d,dse=max(a.dse,b.dse))
def fmt(r): return f"n={r['n']:>7} fx={r['fx']:>5} days={r['days']:>2} ROI={r['roi']*100:+6.1f}% ±{1.96*r['se']*100:4.1f}  win-hp={r['d']*100:+5.2f}pp ±{1.96*r['dse']*100:4.2f} (t={r['d']/r['dse']:+.1f})"
def tri(x,label):
    for nm,m in (('train',x.train==1),('test ',x.train==0),('all  ',x.train>=0)):
        y=x[m]
        if len(y)<20: print(f"  {label:38s} {nm} (n<20)"); continue
        print(f"  {label:38s} {nm} {fmt(both(y))}")
