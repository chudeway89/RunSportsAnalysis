import pandas as pd
p='/home/user/gsley/engine/cache/panel/outcomes.parquet'
d=pd.read_parquet(p,columns=['eid','mid','mdesc','spec','desc','odds','hp','ret','res','score','ht','day','sport'],filters=[('sport','==','football')])
for c in ["mdesc","spec","desc","mid","res"]: d[c]=d[c].astype(object).fillna('').astype(str)
pd.set_option('display.width',250,'display.max_rows',400,'display.max_colwidth',60)
for m in ['1','10','11','12','13','29','31','32','33','34','60','30','26','21','450001','450002','15','63','64','75','55','56']:
    x=d[d.mid==m]
    print('==',m, x.mdesc.iloc[0] if len(x) else None, len(x), x.eid.nunique())
    print(x.groupby(['spec','desc']).agg(n=('hp','size'),hp=('hp','mean'),win=('res',lambda s:(s=='W').mean()),void=('res',lambda s:(s=='V').mean()),ret=('ret','mean'),oh=('odds','mean')).sort_values('n',ascending=False).head(12))
x=d[d.mid=='1']
print(x.score.astype(str).value_counts().head(5), x.ht.astype(str).value_counts().head(5), x.score.isna().mean(), x.ht.isna().mean())
print(d.groupby('day',observed=True).eid.nunique().to_string())
# void fixtures
v=x.groupby('eid',observed=True).res.apply(lambda s:(s=='V').all())
print('void 1x2 fixtures',v.sum(), len(v))
print(d[d.eid.isin(v[v].index[:2])][['eid','mid','desc','res','score','ht','ret']].head(8))
# overround check per market
for m,s in [('1',''),('11',''),('10',''),('18','total=2.5'),('18','total=3'),('16','hcp=0'),('29','')]:
    x=d[(d.mid==m)&(d.spec==s)]
    g=x.groupby('eid',observed=True).agg(h=('hp','sum'),o=('odds',lambda o:(1/o).sum()))
    print(m,s,g.h.mean(),g.o.mean())
