import sys; sys.path.insert(0,'.')
from common import *
pd.set_option('display.width',250)
d=load(['eid','sport','day','mid','mdesc','spec','desc','odds','hp','ret','res'])
d['ov']=d.odds*d.hp; d['win']=(d.res=='W').astype(float)
fb=d[d.sport=='football']
print(fb[fb.mid=='1'].desc.value_counts().head(5)); print(fb[fb.mid=='18'][['spec','desc']].astype(str).value_counts().head(8))
# 1. void mechanics: ret = stated + void*(1-stated)?
print('\n== void mechanics: realised vs stated vs stated+void*margin')
for mid,nm in [('11','DNB'),('12','Home No Bet'),('13','Away No Bet'),('16','Asian Hcp'),('18','Over/Under'),('64','1H DNB'),('86','2H DNB')]:
    x=fb[fb.mid==mid]; v=(x.res=='V').mean(); st=x.ov.mean()
    m,se,N,G=cl(x.ret.values,x.day.values)
    print('%-14s n=%7d void=%.3f realised=%.4f (se %.4f) stated=%.4f stated+void*(1-stated)=%.4f'%(nm,N,v,m,se,st,st+v*(1-st)))
# 2. win-hp on NON-void rows, football, by band & period (train<=11-15, test after), day-clustered
nv=fb[fb.res!='V'].copy(); nv['per']=np.where(nv.day<='2026-11-15','train','test')
print('\n== football calibration of hp on decided outcomes (win-hp), day-clustered')
for b,x in nv.groupby('band',observed=True):
    o=[]
    for p in ['train','test']:
        y=x[x.per==p]; m,se,N,G=cl((y.win-y.hp).values,y.day.values); o.append('%s %+.4f (se %.4f, n=%d, days=%d)'%(p,m,se,N,G))
    print(b,' | '.join(o))
# 3. 1X2 by band and period: ret, stated, win-hp
print('\n== football 1X2 by band: return and win-hp; se by day')
x1=fb[fb.mid=='1'].copy(); x1['per']=np.where(x1.day<='2026-11-15','train','test')
for b,x in x1.groupby('band',observed=True):
    for p in ['train','test','all']:
        y=x if p=='all' else x[x.per==p]
        m,se,N,G=cl(y.ret.values-1,y.day.values); g,gse,_,_=cl((y.win-y.hp).values,y.day.values)
        print('%-10s %-5s n=%6d ret=%+.3f (se %.3f) stated=%+.3f win-hp=%+.4f (se %.4f) z=%.1f'%(b,p,N,m,se,y.ov.mean()-1,g,gse,g/gse))
# same for basketball ML 219 and hockey
for sp,mid in [('basketball','219'),('ice hockey','406'),('ice hockey','1')]:
    x=d[(d.sport==sp)&(d.mid==mid)&(d.res!='V')]
    print('\n==',sp,mid)
    for b,y in x.groupby('band',observed=True):
        if len(y)<200: continue
        m,se,N,G=cl(y.ret.values-1,y.day.values); g,gse,_,_=cl((y.win-y.hp).values,y.day.values)
        print('%-10s n=%6d ret=%+.3f (se %.3f) stated=%+.3f win-hp=%+.4f (se %.4f) z=%.1f'%(b,N,m,se,y.ov.mean()-1,g,gse,g/gse))
# 4. BH over the market tables
from scipy import stats
for fn in ['markets_all.csv','markets_lt22.csv']:
    t=pd.read_csv(fn); t=t[t.void<0.03].copy()   # exclude void-mechanical markets
    t['p']=2*stats.norm.sf(abs(t.z_gap)); t=t.sort_values('p'); m=len(t)
    t['bh']=t.p*m/np.arange(1,m+1)
    print('\n==',fn,'markets with <3% voids:',m,' Bonferroni z>=%.2f'%stats.norm.isf(0.025/m))
    print(t[t.bh<0.10][['key','n','fx','ret','stated','gap','gap_se','z_gap','p','bh']].to_string())
