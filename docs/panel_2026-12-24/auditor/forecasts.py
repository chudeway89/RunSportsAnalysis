# Our own stated probabilities (forecasts.jsonl) v the bookmaker's hp. Result from the board where matched, else ledger.
import json,pandas as pd,numpy as np,math
G='/home/user/gsley/papertrade/'
F=pd.DataFrame([json.loads(l) for l in open(G+'forecasts.jsonl') if l.strip()]); print('forecast rows',len(F),'unique legs',F.key.nunique(),'dates',F.date.min(),F.date.max())
F=F.drop_duplicates('key')
M=pd.read_pickle('legs_m.pkl')[['key','res','bres','bhp','bodds','day','ko']]
F=F.merge(M,on='key',how='left'); F['r']=F.bres.fillna(F.res)
print('result source: board',F.bres.notna().sum(),'| ledger only',(F.bres.isna()&F.res.notna()).sum(),'| unsettled',F.r.isna().sum(),'| voids',(F.r=='V').sum())
d=F[F.r.isin(['W','L'])].copy(); d['y']=(d.r=='W').astype(float); d['kd']=pd.to_datetime(d.ko,unit='ms').dt.strftime('%Y-%m-%d').fillna(d.date)
n=len(d); print('decided',n,'days',d.kd.nunique(),'| won %.1f%% | our p %.1f%% | house hp %.1f%% | mean (p-hp) %+.2fpp, sd %.2fpp, range %+.0f..%+.0f'%(100*d.y.mean(),100*d.p.mean(),100*d.hp.mean(),100*(d.p-d.hp).mean(),100*(d.p-d.hp).std(),100*(d.p-d.hp).min(),100*(d.p-d.hp).max()))
def cl(x,g): mu=x.mean(); s=(x-mu).groupby(g).sum(); k=len(s); return mu,math.sqrt((s**2).sum())/len(x)*math.sqrt(k/(k-1))
for nm,q in (('ours',d.p),('house',d.hp)):
    print(f'{nm:6} Brier {((q-d.y)**2).mean():.4f} | log loss {-(d.y*np.log(q)+(1-d.y)*np.log(1-q)).mean():.4f} | win-minus-p {100*(d.y-q).mean():+.2f}pp')
db=(d.p-d.y)**2-(d.hp-d.y)**2; mu,se=cl(db,d.kd); print('Brier(ours)-Brier(house) %+.5f se %.5f t %+.2f  (negative = ours better)'%(mu,se,mu/se))
e,es=cl(d.y-d.hp,d.kd); print('edge of forecast legs v house: %+.2fpp se %.2f t %+.2f | singles roi %+.1f%%'%(100*e,100*es,e/es,100*(d.y*d.odds-1).mean()))
# does the adjustment carry information? regress (y-hp) on (p-hp)
x=d.p-d.hp; yy=d.y-d.hp; b=(x*yy).sum()/(x*x).sum(); res=yy-b*x; s=(x*res).groupby(d.kd).sum(); seb=math.sqrt((s**2).sum())/(x*x).sum()
print('slope of (won-hp) on (p-hp): %.2f se %.2f (1 = adjustments fully right, 0 = no information)'%(b,seb))
d['adj']=pd.cut(x,[-1,-0.02,0.02,0.05,1],labels=['p below hp by 2pp+','within 2pp','p above by 2-5pp','p above by 5pp+'])
print(d.groupby('adj',observed=True).agg(n=('y','size'),won=('y','mean'),p=('p','mean'),hp=('hp','mean')).round(3).to_string())
d['pb']=pd.cut(d.p,[0,0.6,0.7,0.8,1]); print(d.groupby('pb',observed=True).agg(n=('y','size'),won=('y','mean'),p=('p','mean'),hp=('hp','mean')).round(3).to_string())
