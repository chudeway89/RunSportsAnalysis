import pandas as pd
p='/home/user/gsley/engine/cache/panel/outcomes.parquet'
d=pd.read_parquet(p,columns=['eid','sport','mid','mdesc','spec','desc','odds','hp','ret','res','score','ht','day'])
print(d.sport.value_counts())
f=d[d.sport=="football"].copy()
for c in ["mdesc","spec","desc","mid"]: f[c]=f[c].astype(str)
print(f.eid.nunique(), f.day.astype(str).min(), f.day.astype(str).max())
g=f.groupby(['mid','mdesc']).agg(n=('eid','size'),fx=('eid','nunique'),specs=('spec','nunique'),descs=('desc',lambda s:'|'.join(s.value_counts().index[:6].astype(str))),sp=('spec',lambda s:'|'.join(s.value_counts().index[:4].astype(str)))).sort_values('n',ascending=False)
pd.set_option('display.width',250,'display.max_rows',300,'display.max_colwidth',70)
print(g.head(120))
print(f.head(5).T)
print(d.dtypes)
