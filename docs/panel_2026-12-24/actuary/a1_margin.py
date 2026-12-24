import sys; sys.path.insert(0,'.')
from common import *
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
d=load(['eid','sport','lg','day','mid','mdesc','odds','hp','ret','res'])
d['ov']=d.odds*d.hp; d['win']=(d.res=='W').astype(float)
d['lgs']=d.lg.astype(str); d['mdesc']=d.mdesc.astype(str)
def tab(df,keys,minn=0,g='eid'):
    rows=[]
    for k,x in df.groupby(keys,observed=True):
        if len(x)<minn: continue
        m,se,N,G=cl(x.ret.values,x[g].values)
        dm,dse,_,_=cl((x.ret-x.ov).values,x[g].values)
        nv=x[x.res!='V']
        rows.append(dict(key=k,n=N,fx=x.eid.nunique(),days=x.day.nunique(),ret=m-1,se=se,stated=x.ov.mean()-1,gap=dm,gap_se=dse,win=nv.win.mean(),hp=nv.hp.mean(),void=(x.res=='V').mean()))
    return pd.DataFrame(rows)
f=lambda t: print(t.to_string(float_format=lambda v:'%.3f'%v))
print('== A. sport x band (return per unit -1; se clustered by fixture)'); f(tab(d,['sport','band'],300))
print('== A2. sport overall, clustered by DAY'); f(tab(d,['sport'],0,'day'))
fb=d[d.sport=='football'].copy(); fb['tier']=fb.lgs.map(tier(fb.lgs))
print('== B. football tier x band'); f(tab(fb,['tier','band']))
print('== B2. football tier overall (day-clustered)'); f(tab(fb,['tier'],0,'day'))
bb=d[d.sport=='basketball'].copy(); bb['tier']=np.where(bb.lgs=='USA / NBA','NBA',np.where(bb.lgs.str.contains('NCAA'),'NCAA',np.where(bb.lgs.str.contains('Euroleague|Eurocup'),'Euro cups','other')))
print('== C. basketball tier x band'); f(tab(bb,['tier','band'],200)); f(tab(bb,['tier'],0,'day'))
hk=d[d.sport=='ice hockey'].copy(); hk['tier']=np.where(hk.lgs=='USA / NHL','NHL','other')
print('== C2. hockey'); f(tab(hk,['tier','band'],200))
# D. market map (sport, market name w/o line), all odds and sub-2.2
d['mk']=d.sport.astype(str)+' | '+d.mid+' '+d.mdesc.str.replace(r'[0-9]+(\.[0-9]+)?','#',regex=True)
t=tab(d,['mk'],3000,'day'); t['z_gap']=t.gap/t.gap_se
print('== D. markets, all prices (day-clustered), sorted by realised return; n tests =',len(t))
f(t.sort_values('ret'))
t.to_csv('markets_all.csv',index=False)
s=d[d.odds<2.2]; t2=tab(s,['mk'],1500,'day'); t2['z_gap']=t2.gap/t2.gap_se
print('== D2. markets, odds<2.2 only; n tests =',len(t2)); f(t2.sort_values('ret'))
t2.to_csv('markets_lt22.csv',index=False)
# E. FLB within market: slope of ret on ln(odds) with market fixed effects, football odds<=10
from scipy import stats
for sp in ['football','basketball','ice hockey']:
    x=d[(d.sport==sp)&(d.odds<=15)].copy()
    x['lo']=np.log(x.odds)
    for nm,col in [('ret',x.ret),('ret-stated',x.ret-x.ov),('stated',x.ov)]:
        y=col-col.groupby(x.mk).transform('mean'); xx=x.lo-x.lo.groupby(x.mk).transform('mean')
        b=(xx*y).sum()/(xx*xx).sum()
        # cluster by day
        e=y-b*xx; sc=(xx*e).groupby(x.day).sum(); se=np.sqrt((sc**2).sum())/(xx*xx).sum()
        print('E.',sp,'within-market slope of',nm,'per unit ln(odds): %.4f se %.4f'%(b,se))
