# under.py: is the 'Under beats hp on integer lines' result a push mispricing, or a general Under tilt in the sample?
import pandas as pd, numpy as np
pd.set_option('display.width',240)
d=pd.read_parquet('fb.parquet',columns=['eid','mid','spec','desc','hp','odds','ret','res','day'])
d=d[d.mid.isin(['18','68','90'])&d.desc.str.startswith('Under')].copy()
d['y']=(d.res=='W').astype(float); d['train']=d.day<='2026-11-15'
intfix=set(d[(d.mid=='18')&(d.spec=='total=3')].eid)
d['hasint']=d.eid.isin(intfix)
def cl(x,g):
    x=np.asarray(x,float); m=x.mean(); s=pd.Series(x-m).groupby(np.asarray(g)).sum(); G=len(s); return m,np.sqrt((s**2).sum())/len(x)*np.sqrt(G/(G-1))
rows=[]
for (mid,spec),g in d.groupby(['mid','spec']):
    if len(g)<1500: continue
    for nm,s in (('all',g),('train',g[g.train]),('test',g[~g.train]),('fix with int lines',g[g.hasint]),('fix without',g[~g.hasint])):
        dd=s[s.res.isin(['W','L'])]
        if len(dd)<300: continue
        e,se=cl(dd.y-dd.hp,dd.day); r,rs=cl(s.ret-1,s.day)
        rows.append(dict(mkt={'18':'FT','68':'1H','90':'2H'}[mid]+' Under '+spec[6:],sub=nm,n=len(s),days=s.day.nunique(),odds=s.odds.mean(),win_minus_hp=e,se_day=se,t=e/se,ret=r,ret_se=rs))
T=pd.DataFrame(rows); print(T.round(4).to_string())
# one pooled number per fixture to avoid counting correlated lines: mean (y-hp) over FT under lines per fixture
for mid,nm in (('18','FT'),('68','1H'),('90','2H')):
    g=d[(d.mid==mid)&d.res.isin(['W','L'])]; f=g.assign(e=g.y-g.hp).groupby(['eid','day','train']).e.mean().reset_index()
    for lab,s in (('all',f),('train',f[f.train]),('test',f[~f.train])):
        m,se=cl(s.e,s.day); print(f'{nm} Unders, fixture-mean (win-hp): {lab} fixtures={len(s)} days={s.day.nunique()} {m:+.4f} se_day {se:.4f} t {m/se:.2f}')
