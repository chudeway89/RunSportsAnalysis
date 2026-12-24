# where is the board cheapest? (a) price paid = mean(hp*odds)-1, no noise; (b) realised return; short-priced football Unders in detail
from lib import *
x=load(['ei','di','sport','mid','fam','side','line','band','train','tier','odds','hp','ret','win','void','day2'])
x['cost']=x.hp*x.odds-1
print('=== price paid if hp were exactly right (mean hp*odds-1), non-exotic, by sport x tier x band')
t=x[(x.fam!='exotic')&x.sport.isin(['football','basketball','ice hockey'])].groupby(['sport','tier','band'],observed=True).cost.mean().unstack().mul(100).round(1); print(t.to_string())
print('\n=== football, by family x band: price paid (hp*odds-1) | realised ROI all-sample')
f=x[x.sport=='football']
a=f.groupby(['fam','band'],observed=True).cost.mean().unstack().mul(100).round(1); print(a.to_string())
t=cl(f,['fam','band']); print((t.pivot(index='fam',columns='band',values='roi')*100).round(1).to_string())
print('\n=== short-priced football Unders (selected in TRAIN by the scan; TEST is the out-of-sample check)')
U=f[f.side.isin(['under','under_h','under_a'])&f.fam.isin(['totals','teamtot','h1','h2'])]
U=U.assign(ob=pd.cut(U.odds,[1,1.05,1.10,1.15,1.20,1.30,1.45,1.6,2.2,4,1000],right=False).astype(str))
for nm,y in (('all Under goal markets (FT, team, 1H, 2H)',U),('FT total Under (18)',U[U.mid==18]),('1st-half Under (68,69,70)',U[U.fam=='h1']),('2nd-half Under',U[U.fam=='h2']),('team-total Under (19,20)',U[U.fam=='teamtot'])):
    print('--',nm)
    for ob in sorted(y.ob.unique(),key=lambda s:float(s[1:].split(',')[0])): tri(y[y.ob==ob],ob)
b1=U[U.odds<1.30]; print('-- Under, odds<1.30, by tier'); 
for tr_ in ['top','other','cupintl','amateur','women','youth']: tri(b1[b1.tier==tr_],tr_)
print('-- mirror: Over goal markets odds<1.30 (same families)')
O=f[f.side.isin(['over','over_h','over_a'])&f.fam.isin(['totals','teamtot','h1','h2'])]; tri(O[O.odds<1.30],'Over odds<1.30'); tri(O[(O.odds>=1.3)&(O.odds<2.2)],'Over 1.30-2.19')
tri(U[(U.odds>=1.3)&(U.odds<2.2)],'Under 1.30-2.19'); tri(U[U.odds>=4],'Under 4.00+'); tri(O[O.odds>=4],'Over 4.00+')
print('-- all football non-exotic by band (favourite-longshot check on hp)')
ne=f[f.fam!='exotic']
for b in ['b1','b2','b3','b4','b5']: tri(ne[ne.band==b],b)
print('-- basketball non-exotic by band'); 
bb=x[(x.sport=='basketball')&(x.fam!='exotic')]
for b in ['b1','b2','b3','b4','b5']: tri(bb[bb.band==b],b)
# one-per-fixture version of the Under<1.30 result (kills within-fixture dependence completely): fixture mean return
g=b1.groupby(['ei','train'],observed=True).agg(r=('ret','mean'),di=('di','first')).reset_index()
for m,nm in ((1,'train'),(0,'test')):
    y=g[g.train==m]; dd=y.groupby('di').r.agg(['sum','size']); mu=y.r.mean()-1; se=np.sqrt(((dd['sum']-(mu+1)*dd['size'])**2).sum())/len(y)
    print(f'fixture-mean return, Under<1.30 {nm}: fixtures={len(y)} mean={mu*100:+.2f}% day-clustered ±{196*se:.2f}')
# daily supply on the board
d=b1.groupby('day2',observed=True).agg(n=('ei','size'),fx=('ei','nunique')); print('Under<1.30 outcomes per board day: median',d.n.median(),'fixtures/day median',d.fx.median())
