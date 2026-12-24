# cost.py: the bookmaker's margin by instrument and by price, and what it costs to BUILD a target price out of legs.
import pandas as pd, numpy as np
pd.set_option('display.width',250,'display.max_rows',300)
p='/home/user/gsley/engine/cache/panel/outcomes.parquet'
d=pd.read_parquet(p,columns=['eid','day','odds','hp','ret','sport'],filters=[('sport','==','football')])
d['day']=d.day.astype(str); d=d[(d.hp>0)&(d.odds>1)]
bands=[1,1.1,1.2,1.3,1.45,1.6,1.8,2.0,2.2,2.6,3,4,6,10,20,50,150,1e6]
d['band']=pd.cut(d.odds,bands,right=False)
def cl(x,g):
    x=np.asarray(x,float); m=x.mean(); s=pd.Series(x-m).groupby(np.asarray(g)).sum(); return m,np.sqrt((s**2).sum())/len(x)
rows=[]
for b,g in d.groupby('band',observed=True):
    r,se=cl(g.ret.values,g.day.values); o=np.exp(np.log(g.odds).mean()); st=(g.odds*g.hp).mean()
    k=-np.log(r)/np.log(o); ks=-np.log(st)/np.log(o)
    rows.append(dict(band=str(b),n=len(g),geo_odds=o,stated_return=st,realised_return=r,se_day=se,cost_per_log_odds=k,stated_cost=ks,
       EV_50x=np.exp(-k*np.log(50)),EV_500x=np.exp(-k*np.log(500)),EV_5000x=np.exp(-k*np.log(5000)),legs_for_50x=np.log(50)/np.log(o)))
print('=== football, every outcome on the board, by price band. EV_Nx = expected return per 1 staked on an accumulator of legs from this band reaching N times the stake ===')
print(pd.DataFrame(rows).round(3).to_string(index=False))
# by instrument family within comparable price bands
R=pd.read_parquet('rows.parquet',columns=['eid','fam','odds','hp','ret','day','pp'])
m=pd.read_parquet('fb.parquet',columns=['eid','mid','spec','odds','hp','ret','day'])
m=m[(m.mid=='1')|((m.mid=='18')&(m.spec=='total=2.5'))].copy(); m['fam']=np.where(m.mid=='1','1X2 (main)','O/U 2.5 (main)'); m['pp']=0.0
R=pd.concat([R,m[R.columns]],ignore_index=True)
R['band']=pd.cut(R.odds,[1.0,1.3,1.6,2.2,4],right=False)
rows=[]
for (f,b),g in R.groupby(['fam','band'],observed=True):
    if len(g)<800: continue
    r,se=cl(g.ret.values-1,g.eid.values)
    rows.append(dict(fam=f,band=str(b),n=len(g),stated_cost=((1-g.pp)*(1-g.odds*g.hp)).mean(),realised=r,se=se))
T=pd.DataFrame(rows)
print('\n=== expected cost per 1 staked (stated: (1-push)*(1-odds*hp)), and realised return, by instrument and price band ===')
for b in T.band.unique():
    print('\nprice band',b); print(T[T.band==b].drop(columns='band').sort_values('stated_cost').round(4).to_string(index=False))
T.to_csv('cost_by_family.csv',index=False)
