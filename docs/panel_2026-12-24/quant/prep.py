# prep.py: reduce the football tape to the markets the consistency model can price. Output: fb.parquet
import pandas as pd, numpy as np
p='/home/user/gsley/engine/cache/panel/outcomes.parquet'
KEEP=['1','10','11','12','13','14','15','16','18','19','20','21','23','24','26','27','28','29','30','31','32','33','34',
      '450001','450002','450003','854','858','58','59','56','57','60','63','64','65','66','68','75','83','85','86','88','90','95','87']
d=pd.read_parquet(p,columns=['eid','mid','mdesc','spec','desc','odds','hp','ret','res','score','ht','day','sport','lg'],filters=[('sport','==','football')])
d['mid']=d.mid.astype(str)
d=d[d.mid.isin(KEEP)].copy()
for c in ['spec','desc','res','score','ht','day','eid','lg','mdesc']: d[c]=d[c].astype(object).fillna('').astype(str)
d=d[d.score.str.contains(':')]
sc=d.score.str.split(':',expand=True); d['h']=sc[0].astype(int); d['a']=sc[1].astype(int)
hs=d.ht.str.split(':',expand=True)
d['h1']=pd.to_numeric(hs[0],errors='coerce'); d['a1']=pd.to_numeric(hs[1],errors='coerce') if hs.shape[1]>1 else np.nan
d.drop(columns=['sport','score','ht'],inplace=True)
d.to_parquet('fb.parquet',index=False)
print(len(d),d.eid.nunique(),d.res.value_counts().to_dict())
