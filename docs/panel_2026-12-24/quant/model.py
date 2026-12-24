# model.py: fit a Dixon-Coles Poisson to the bookmaker's own 1X2 + O/U2.5 probabilities per fixture,
# price derivative markets from it, write rows.parquet (one row per derivative outcome: hp, model p, result).
import pandas as pd, numpy as np, re, time
from scipy.stats import poisson
t0=time.time()
d=pd.read_parquet('fb.parquet')
TRAIN_END='2026-11-15'
G=13; I,J=np.meshgrid(np.arange(G),np.arange(G),indexing='ij'); k=np.arange(G)
fx=d.drop_duplicates('eid').set_index('eid')[['day','h','a','h1','a1','lg']]
m1=d[d.mid=='1'].pivot_table(index='eid',columns='desc',values='hp',aggfunc='first')
o25=d[(d.mid=='18')&(d.spec=='total=2.5')&(d.desc.str.startswith('Over'))].groupby('eid').hp.first()
fx=fx.join(m1).join(o25.rename('pO')).dropna(subset=['Home','Draw','Away','pO'])
fx['train']=fx.day<=TRAIN_END
F=len(fx); print('fixtures with 1X2+O/U2.5:',F,'train',fx.train.sum(),'test',(~fx.train).sum(),'days',fx.day.nunique())
# total goals mu from P(over 2.5) (Dixon-Coles tau leaves the total-goal distribution of the 0..2 block unchanged)
lo=np.full(F,0.05); hi=np.full(F,9.0); tgt=1-fx.pO.values
for _ in range(50):
    mu=(lo+hi)/2; v=np.exp(-mu)*(1+mu+mu*mu/2); hi=np.where(v<tgt,mu,hi); lo=np.where(v<tgt,lo,mu)
mu=(lo+hi)/2
def mat(lh,la,rho):
    M=poisson.pmf(k[None,:],lh[:,None])[:,:,None]*poisson.pmf(k[None,:],la[:,None])[:,None,:]
    if rho!=0:
        M=M.copy()
        M[:,0,0]*=np.clip(1-lh*la*rho,0.01,None); M[:,0,1]*=np.clip(1+lh*rho,0.01,None)
        M[:,1,0]*=np.clip(1+la*rho,0.01,None); M[:,1,1]*=(1-rho)
    return M/M.sum((1,2),keepdims=True)
def fit(rho,mu_):
    lo=np.full(len(mu_),0.02); hi=np.full(len(mu_),0.98); sup=(fx.Home-fx.Away).values
    for _ in range(40):
        s=(lo+hi)/2; M=mat(mu_*s,mu_*(1-s),rho)
        v=(M*(I>J)).sum((1,2))-(M*(I<J)).sum((1,2)); hi=np.where(v>sup,s,hi); lo=np.where(v>sup,lo,s)
    s=(lo+hi)/2; return s,mat(mu_*s,mu_*(1-s),rho)
best=None
for rho in np.arange(-0.20,0.101,0.02):
    s,M=fit(rho,mu); r=(M*(I==J)).sum((1,2))-fx.Draw.values
    mse=(r[fx.train.values]**2).mean()
    print(f' rho {rho:+.2f}: model draw - house draw mean {r.mean():+.4f} sd {r.std():.4f} train rmse {mse**.5:.4f}')
    if best is None or mse<best[0]: best=(mse,rho,s,M,r)
_,RHO,s,M,r=best
print('chosen rho',round(RHO,2),'| draw residual: mean %.4f sd %.4f p1 %.4f p99 %.4f'%(r.mean(),r.std(),*np.percentile(r,[1,99])))
fx['lh']=mu*s; fx['la']=mu*(1-s); fx['dres']=r
# half share from realised TRAIN goals; half rho by likelihood of realised 1H draw in train
tr=fx[fx.train&fx.h1.notna()]
SH=(tr.h1+tr.a1).sum()/(tr.h+tr.a).sum(); print('1st-half goal share (train, realised): %.4f on %d fixtures'%(SH,len(tr)))
y1=(tr.h1==tr.a1).values; idx=fx.index.get_indexer(tr.index); bl=None
for rh in np.arange(-0.3,0.31,0.05):
    Mh=mat(fx.lh.values[idx]*SH,fx.la.values[idx]*SH,rh); pdw=(Mh*(I==J)).sum((1,2))
    ll=(np.log(pdw)*y1+np.log(1-pdw)*(~y1)).sum()
    if bl is None or ll>bl[0]: bl=(ll,rh,pdw.mean(),y1.mean())
RH=bl[1]; print('half rho %.2f (model 1H draw %.3f v realised %.3f)'%(RH,bl[2],bl[3]))
M1=mat(fx.lh.values*SH,fx.la.values*SH,RH); M2=mat(fx.lh.values*(1-SH),fx.la.values*(1-SH),RH)
MM={'ft':M,'h1':M1,'h2':M2}
T=I+J; D=I-J; Z=np.zeros((G,G),bool)
def rng(desc):  # goal bounds: '0','0-1','3+','2-3+'
    m=re.fullmatch(r'(\d+)(?:-(\d+))?(\+)?',desc.strip())
    if not m: return None
    a=int(m.group(1)); b=m.group(2); plus=m.group(3)
    if plus: return a,99
    return (a,int(b)) if b else (a,a)
def spec_total(spec):
    m=re.search(r'total=([\d.]+)',spec); return float(m.group(1)) if m else None
def ou(X,spec,desc):
    t=spec_total(spec)
    if t is None: return None
    if desc.startswith('Over'): return X>t, X==t
    if desc.startswith('Under'): return X<t, X==t
def res3(desc,Dm):
    return {'Home':Dm>0,'Draw':Dm==0,'Away':Dm<0}.get(desc)
def mask(mid,spec,desc):
    """returns (family, half, win mask, push mask) or None"""
    half='ft'
    if mid in('60','63','64','65','66','68','75'): half='h1'
    if mid in('83','85','86','87','88','90','95'): half='h2'
    hn={'ft':'','h1':'1H ','h2':'2H '}[half]
    if mid in('18','68','90'):
        r=ou(T,spec,desc)
        if r is None: return None
        t=spec_total(spec)
        if mid=='18' and t==2.5: return None
        return (hn+'O/U '+('integer line' if t==int(t) else 'half line'),half,r[0],r[1])
    if mid in('19','20'):
        r=ou(I if mid=='19' else J,spec,desc)
        return None if r is None else ('Team total '+('home' if mid=='19' else 'away'),half,r[0],r[1])
    if mid in('16','66','88'):
        m=re.fullmatch(r'hcp=(-?[\d.]+)',spec)
        if not m: return None
        hc=float(m.group(1)); adj=D+hc
        w=adj>0 if desc.startswith('Home') else adj<0 if desc.startswith('Away') else None
        if w is None: return None
        return (hn+'Asian hcp '+('whole line' if hc==int(hc) else 'half line'),half,w,adj==0)
    if mid in('14','65','87'):
        m=re.fullmatch(r'hcp=(\d+):(\d+)',spec)
        if not m: return None
        w=res3(desc.split(' ')[0],D+int(m.group(1))-int(m.group(2)))
        return None if w is None else (hn+'3-way handicap',half,w,Z)
    if mid in('60','83'):
        w=res3(desc,D); return None if w is None else (hn+'1X2',half,w,Z)
    if mid in('10','63','85'):
        w={'Home or Draw':D>=0,'Draw or Away':D<=0,'Home or Away':D!=0}.get(desc)
        return None if w is None else (hn+'Double chance',half,w,Z)
    if mid in('11','64','86'):
        w={'Home':D>0,'Away':D<0}.get(desc); return None if w is None else (hn+'Draw no bet',half,w,D==0)
    if mid=='12':
        w={'Draw':D==0,'Away':D<0}.get(desc); return None if w is None else ('Home no bet',half,w,D>0)
    if mid=='13':
        w={'Draw':D==0,'Home':D>0}.get(desc); return None if w is None else ('Away no bet',half,w,D<0)
    if mid in('29','75','95'):
        g=(I>0)&(J>0); w={'Yes':g,'No':~g}.get(desc); return None if w is None else (hn+'Both teams to score',half,w,Z)
    if mid=='30':
        w={'Both teams':(I>0)&(J>0),'None':T==0,'Only Home':(I>0)&(J==0),'Only Away':(I==0)&(J>0)}.get(desc)
        return None if w is None else ('Teams to score (4-way)',half,w,Z)
    if mid in('31','32'):
        c=(J==0) if mid=='31' else (I==0); w={'Yes':c,'No':~c}.get(desc); return None if w is None else ('Clean sheet',half,w,Z)
    if mid in('33','34'):
        c=((D>0)&(J==0)) if mid=='33' else ((D<0)&(I==0)); w={'Yes':c,'No':~c}.get(desc); return None if w is None else ('Win to nil',half,w,Z)
    if mid in('26','27','28'):
        X={'26':T,'27':I,'28':J}[mid]; w={'Even':X%2==0,'Odd':X%2==1}.get(desc)
        return None if w is None else ('Odd/even'+('' if mid=='26' else ' team'),half,w,Z)
    if mid in('854','858'):
        t=spec_total(spec); c=((D>0) if mid=='854' else (D<0))|(T>t); w={'Yes':c,'No':~c}.get(desc)
        return None if w is None else ('Win-or-Over combo',half,w,Z)
    if mid in('450001','450002','450003'):
        X={'450001':T,'450002':I,'450003':J}[mid]; r=rng(desc)
        return None if r is None else ('Goal bounds'+('' if mid=='450001' else ' team'),half,(X>=r[0])&(X<=r[1]),Z)
    if mid in('21','23','24'):
        X={'21':T,'23':I,'24':J}[mid]; r=rng(desc)
        return None if r is None else ('Exact goals'+('' if mid=='21' else ' team'),half,(X>=r[0])&(X<=r[1]),Z)
    if mid=='15':
        m=re.fullmatch(r'(Home|Away) by (\d+)(\+)?',desc)
        if desc=='Draw': return ('Winning margin',half,D==0,Z)
        if not m: return None
        sgn=1 if m.group(1)=='Home' else -1; n=int(m.group(2)); w=(sgn*D>=n) if m.group(3) else (sgn*D==n)
        return ('Winning margin',half,w,Z)
    return None
d=d[d.eid.isin(fx.index)&~((d.mid=='1'))].copy()
d['fi']=fx.index.get_indexer(d.eid)
out=[]; skipped=0
pois_le1=lambda lam: np.exp(-lam)*(1+lam)
for (mid,spec,desc),g in d.groupby(['mid','spec','desc'],sort=False):
    fi=g.fi.values
    if mid in('58','59','56','57'):
        lh,la=fx.lh.values[fi],fx.la.values[fi]
        if mid=='59': p=pois_le1((lh+la)*SH)*pois_le1((lh+la)*(1-SH)); fam='Both halves under 1.5'
        elif mid=='58': p=(1-pois_le1((lh+la)*SH))*(1-pois_le1((lh+la)*(1-SH))); fam='Both halves over 1.5'
        else:
            l=lh if mid=='56' else la; p=(1-np.exp(-l*SH))*(1-np.exp(-l*(1-SH))); fam='Team scores in both halves'
        if desc=='No': p=1-p
        elif desc!='Yes': skipped+=len(g); continue
        pw=p; pp=np.zeros(len(g))
    else:
        r=mask(mid,spec,desc)
        if r is None: skipped+=len(g); continue
        fam,half,W,P=r; X=MM[half][fi]
        pw=(X*W).sum((1,2)); pp=(X*P).sum((1,2)) if P.any() else np.zeros(len(g))
    o=g[['eid','mid','spec','desc','odds','hp','ret','res','day']].copy()
    o['fam']=fam; o['pw']=pw; o['pp']=pp
    out.append(o)
R=pd.concat(out,ignore_index=True)
R['pm']=R.pw/(1-R.pp).clip(lower=1e-9)   # model probability conditional on no push (comparable with hp, which sums to 1 across the two sides)
R['train']=R.day<=TRAIN_END
R.to_parquet('rows.parquet',index=False); fx.to_parquet('fx.parquet')
print('priced rows',len(R),'skipped',skipped,'families',R.fam.nunique(),'secs',round(time.time()-t0,1))
