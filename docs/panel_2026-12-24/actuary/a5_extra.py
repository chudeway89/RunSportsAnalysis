import sys, json; sys.path.insert(0,'.')
from common import *
d=load(['eid','sport','day','mid','desc','odds','hp','ret','res'])
x1=d[(d.sport=='football')&(d.mid=='1')&(d.res!='V')].copy(); x1['w']=(x1.res=='W').astype(float)
x1['rk']=x1.groupby('eid',observed=True).odds.rank(method='first')
x1['role']=np.where(x1.rk==1,'favourite',np.where(x1.desc.astype(str)=='Draw','draw','outsider'))
x1['per']=np.where(x1.day<='2026-11-15','train','test')
print('== football 1X2 by role (favourite = shortest of the three prices); se by day')
for r in ['favourite','draw','outsider']:
    for p in ['train','test','all']:
        y=x1[x1.role==r]; y=y if p=='all' else y[y.per==p]
        m,se,N,G=cl(y.ret.values-1,y.day.values); g,gse,_,_=cl((y.w-y.hp).values,y.day.values)
        print('%-9s %-5s n=%5d days=%2d meanodds=%.2f ret=%+.3f (se %.3f) stated=%+.3f win-hp=%+.4f (se %.4f) z=%.1f'%(r,p,N,G,y.odds.mean(),m,se,(y.odds*y.hp).mean()-1,g,gse,g/gse))
y=x1[x1.role=='favourite']
for a,b in [(1,1.3),(1.3,1.6),(1.6,2.0),(2.0,2.6),(2.6,9)]:
    z=y[(y.odds>=a)&(y.odds<b)]; m,se,N,G=cl(z.ret.values-1,z.day.values); g,gse,_,_=cl((z.w-z.hp).values,z.day.values)
    print('  favourite %.1f-%.1f n=%5d ret=%+.3f (se %.3f) win-hp=%+.4f (se %.4f)'%(a,b,N,m,se,g,gse))
# ---- our own ticket ledger: return per unit by number of legs
L=[json.loads(l) for l in open('/home/user/gsley/papertrade/ticket_ledger.jsonl')]
t=pd.DataFrame(L); print('\nledger columns',list(t.columns)); 
t=t[t.status.isin(['WON','DEAD'])].copy(); t['ret']=pd.to_numeric(t.ret,errors='coerce').fillna(0)
t['nl']=t.legs.apply(lambda v: len(v) if isinstance(v,list) else v)
t['b']=pd.cut(t.nl,[0,3,6,10,15,25,60],labels=['1-3','4-6','7-10','11-15','16-25','26+'])
g=t.groupby('b',observed=True).agg(tickets=('ret','size'),won=('status',lambda s:(s=='WON').sum()),ret=('ret','mean'),maxret=('ret','max'),days=('day','nunique'))
print(g.to_string()); print('all: tickets %d won %d mean return per unit %.3f'%(len(t),(t.status=='WON').sum(),t.ret.mean()))
# cluster by day
dd=t.groupby('day').ret.agg(['sum','size']); m=dd['sum'].sum()/dd['size'].sum(); se=np.sqrt(((dd['sum']-m*dd['size'])**2).sum())/dd['size'].sum()
print('return per unit %.3f, se by day %.3f, days %d'%(m,se,len(dd)))
