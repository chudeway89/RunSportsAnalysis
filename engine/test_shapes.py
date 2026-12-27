# IDEA 20: how often do short tickets win, by the kind of leg used, and what does it cost? Settled tape only.
# Random tickets drawn from one day's top-league legs (stated margin <= 9%), no selection. Usage: python3 test_shapes.py
import pandas as pd,numpy as np
TOP=(r'England / (?:Premier League|Championship|League One|League Two)$|Spain / LaLiga|Italy / Serie A|Germany / (?:Bundesliga|2\. B|BBL)|France / (?:Ligue 1|LNB)|USA / N[BHF]|'
     r'Netherlands / Ered|Belgium / Pro|Scotland / Prem|Portugal / Liga|Turkiye / Super|Spain / Liga ACB|Sweden / SHL|Germany / DEL|Finland / Liiga')
d=pd.read_parquet('cache/panel/outcomes.parquet',columns=['eid','sport','lg','mid','spec','desc','odds','hp','ret','day'],filters=[('mid','in',['1','11','16','18','219','223','225','410','406'])])
for c in ('eid','sport','lg','mid','spec','desc','day'): d[c]=d[c].astype(object)
d['spec']=d.spec.where(d.spec.notna(),''); d['eid']=pd.factorize(d.eid)[0]
d=d[d.lg.str.contains(TOP,regex=True)&(1-d.odds*d.hp).between(-.05,.09)&~d.spec.str.contains(r'\.(?:25|75)$')]
print(len(d),'legs,',d.eid.nunique(),'fixtures,',d.day.nunique(),'days')
rng=np.random.default_rng(1)
def sim(q,name,n=3,N=40000):
    g=[x[['eid','ret','odds','hp']].to_numpy(float) for _,x in q.groupby('day') if x.eid.nunique()>=n+1]; M=[]; per=N//len(g)
    for a in g:
        i=a[rng.integers(len(a),size=(per,n))]; e=np.sort(i[:,:,0],axis=1); i=i[(np.diff(e,axis=1)>0).all(axis=1)]
        r=i[:,:,1].prod(1); M.append([(r>1).mean(),r.mean(),i[:,:,2].prod(1).mean(),i[:,:,3].prod(1).mean()])
    M=np.array(M); se=M.std(0,ddof=1)/len(M)**.5
    print(f'{name:44} {n} legs, {len(g)} days: pays {M[:,2].mean():.2f}x, wins {100*M[:,0].mean():.1f}% ± {200*se[0]:.1f} (priced {100*M[:,3].mean():.1f}%), return {M[:,1].mean():.2f} ± {2*se[1]:.2f}')
b=lambda a,c:d[(d.odds>=a)&(d.odds<=c)]; f=d[d.sport=='football']
for n in (2,3): sim(b(1.30,1.50),'any 1.30-1.50',n); sim(b(1.60,2.10),'any 1.60-2.10',n)
sim(f[(f.mid=='1')&(f.desc!='Draw')&f.odds.between(1.6,2.4)],'football match winner 1.60-2.40')
sim(f[((f.mid=='11')|((f.mid=='16')&f.spec.isin(['hcp=0','hcp=1','hcp=-1'])))&f.odds.between(1.3,1.55)],'football refund lines 1.30-1.55')
sim(d[(d.mid=='223')&d.odds.between(1.3,1.5)],'basketball handicap 1.30-1.50')
x=f[(f.mid=='1')&(f.desc=='Draw')]; print('draws: priced %.1f%%, actual %.1f%%, n %d'%(100*x.hp.mean(),100*(x.ret>0).mean(),len(x)))
