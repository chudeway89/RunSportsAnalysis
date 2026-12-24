import pandas as pd
p='/home/user/gsley/engine/cache/panel/outcomes.parquet'
d=pd.read_parquet(p,columns=['eid','sport','mid','mdesc','spec','desc','odds','hp','ret','res','score','ht','day'],filters=[('sport','==','football')])
for c in ["mdesc","spec","desc","mid","res"]: d[c]=d[c].astype(str)
pd.set_option('display.width',250,'display.max_rows',400,'display.max_colwidth',60)
for m in ['1','10','11','12','13','16','18','19','20','29','31','32','33','34','59','58','854','858','68','60','66','14','547','30','56','55']:
    x=d[d.mid==m]
    print('==',m, x.mdesc.iloc[0] if len(x) else None, len(x), x.eid.nunique())
    print(x.groupby(['spec','desc']).agg(n=('hp','size'),hp=('hp','mean'),win=('res',lambda s:(s=='W').mean()),void=('res',lambda s:(s=='V').mean()),q=('res',lambda s:(s=='Q').mean()),ret=('ret','mean'),ov=('odds',lambda s:0)).sort_values('n',ascending=False).head(14))
print(d.res.value_counts())
print(d[(d.mid=='16')&(d.spec=='hcp=-1')].head(6))
print(d[(d.mid=='16')&(d.spec.str.contains('.25|.75'))].head(6))
x=d[d.mid=='1'];print((x.hp*x.odds).describe()); print(x.groupby('eid').hp.sum().describe())
print(d.hp.isna().mean(), (d.hp<=0).mean())
