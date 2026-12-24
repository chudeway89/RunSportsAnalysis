import pandas as pd, numpy as np
p='/home/user/gsley/engine/cache/panel/outcomes.parquet'
d=pd.read_parquet(p,columns=['eid','sport','lg','day','mid','mdesc','odds','hp','ret','res'])
print(d.shape, d.eid.nunique(), d.day.nunique())
print(d.dtypes)
print(d.sport.value_counts())
print(d.res.value_counts())
print(d[['odds','hp','ret']].describe())
d['ov']=d.odds*d.hp
print(d.ov.describe(percentiles=[.01,.05,.25,.5,.75,.95,.99]))
print(d.groupby('sport').agg(n=('ret','size'),fx=('eid','nunique'),ret=('ret','mean'),ov=('ov','mean')))
print(d.groupby(['sport','mid','mdesc']).size().sort_values(ascending=False).head(60))
print(d.groupby('sport').lg.nunique())
print(d[d.sport==d.sport.value_counts().index[0]].groupby('lg').eid.nunique().sort_values(ascending=False).head(70).to_string())
print(d.groupby('day').eid.nunique().to_string())
