# ridge logistic: win ~ logit(hp) + pre-registered features. fit on TRAIN (<=15 Nov), evaluate on TEST.
from lib import *
import scipy.sparse as sp
from scipy.optimize import minimize
from scipy.special import expit
x=load(['ei','di','sport','fam','side','band','train','wkend','hour','tier','lgg','favtype','favrel','line','odds','hp','ret','win','void','day2'])
x=x[x.void==0].reset_index(drop=True)
x['line']=x.line.fillna(-1).astype(str)
hp=x.hp.clip(1e-5,1-1e-5).values.astype(float); z=np.log(hp/(1-hp))
TERMS=[['sport'],['sport','fam','side'],['tier','side'],['sport','fam','band'],['wkend','side'],['hour','side'],['lgg','side'],['favtype','side'],['favrel','fam'],['line','side']]
def build(terms):
    cols=[];names=[];off=0;rows=np.arange(len(x))
    blocks=[sp.csr_matrix(z[:,None])]; names=['z']
    # slope by sport
    c=x.sport.cat.codes.values; blocks.append(sp.csr_matrix((z,(rows,c)),shape=(len(x),c.max()+1))); names+=['z:'+s for s in x.sport.cat.categories]
    for t in terms:
        k=x.groupby(t,observed=True).ngroup().values
        lab=x[t].astype(str).agg('|'.join,axis=1) if False else None
        blocks.append(sp.csr_matrix((np.ones(len(x)),(rows,k)),shape=(len(x),k.max()+1)))
        u=x[t].drop_duplicates().assign(k=lambda d:x.loc[d.index].groupby(t,observed=True).ngroup().values) if False else None
        g=pd.DataFrame({'k':k}).join(x[t]).drop_duplicates('k').sort_values('k')
        names+=['+'.join(t)+'='+'|'.join(map(str,r)) for r in g[t].itertuples(index=False)]
    return sp.hstack(blocks).tocsr(),names
def fit(X,y,lam,pen,w0=None):
    def f(w):
        e=X@w; p=expit(e); l=-(y*np.log(p+1e-12)+(1-y)*np.log(1-p+1e-12)).sum()+0.5*lam*((w*pen)**2).sum()
        return l, X.T@(p-y)+lam*pen*pen*w
    w0=np.zeros(X.shape[1]) if w0 is None else w0
    if w0.sum()==0: w0[0]=1.0
    r=minimize(f,w0,jac=True,method='L-BFGS-B',options={'maxiter':300,'maxfun':400}); return r.x
def ll(p,y): return -(y*np.log(p)+(1-y)*np.log(1-p))
y=x.win.values.astype(float); tr=x.train.values==1; te=~tr
# baseline recalibration: z + z:sport + sport intercepts
Xb,nb=build([['sport']]); penb=np.r_[0,np.zeros(len(nb)-1)]
wb=fit(Xb[tr],y[tr],1e-3,np.ones(len(nb))); pb=expit(Xb@wb)
X,names=build(TERMS); print('columns',X.shape[1],'train rows',tr.sum(),'test rows',te.sum())
pen=np.ones(len(names)); pen[0]=0  # slope unpenalised (prior 1 via init)
# choose ridge by inner time split (train<=31 Oct / validate 1-15 Nov)
inner=tr&(x.day2.astype(str).values<='2026-10-31'); val=tr&~inner
best=None
for lam in (3,30,300,3000):
    w=fit(X[inner],y[inner],lam,pen); l=ll(expit(X[val]@w).clip(1e-9,1-1e-9),y[val]).mean()
    l0=ll(hp[val],y[val]).mean(); print(f'lambda {lam}: inner-validation logloss {l:.6f} v raw hp {l0:.6f}')
    if best is None or l<best[0]: best=(l,lam)
lam=best[1]; w=fit(X[tr],y[tr],lam,pen); p=expit(X@w).clip(1e-9,1-1e-9)
x['p']=p; x['pb']=pb.clip(1e-9,1-1e-9)
print('\nchosen lambda',lam,' slope on logit(hp):',round(w[0],4),' sport slope adj:',dict(zip(names[1:9],np.round(w[1:9],3))))
co=pd.Series(w[9:],index=names[9:]); print('largest coefficients (logit units):'); print(co.reindex(co.abs().sort_values(ascending=False).index).head(25).round(3).to_string())
# TEST log-loss, fixture-clustered difference
def cmp(m,lab):
    d1=(ll(x.p[m],y[m])-ll(hp[m],y[m])); d2=(ll(x.pb[m],y[m])-ll(hp[m],y[m])); d3=ll(x.p[m],y[m])-ll(x.pb[m],y[m])
    out=[]
    for d in (d1,d2,d3):
        g=d.groupby(x.ei[m]).sum(); n=m.sum(); G=len(g); mean=d.mean(); se=np.sqrt(((g-mean*x.ei[m].groupby(x.ei[m]).size())**2).sum())/n
        out.append(f'{mean*1e4:+.2f}±{1.96*se*1e4:.2f}')
    print(f'{lab:28s} n={m.sum():>8} raw-hp logloss {ll(hp[m],y[m]).mean():.5f} | x1e-4 change: model-hp {out[0]}  recal-hp {out[1]}  model-recal {out[2]}  (negative = better than)')
print('\nTEST period log-loss (lower is better):')
cmp(te,'all test'); cmp(tr,'(train, in-sample)')
for s in ['football','basketball','ice hockey']: cmp(te&(x.sport.values==s),'test '+s)
cmp(te&(x.odds.values<2.2),'test odds<2.2'); cmp(te&(x.fam.values!='exotic'),'test non-exotic')
# betting on TEST where model says EV>0
print('\nTEST: flat stake on every outcome the model calls positive-EV (model p x odds > threshold)')
x['ev']=x.p*x.odds
for lab,mk in (('all',te),('odds<4',te&(x.odds.values<4)),('odds<2.2',te&(x.odds.values<2.2)),('non-exotic odds<4',te&(x.odds.values<4)&(x.fam.values!='exotic'))):
    for th in (1.0,1.02,1.05):
        s=x[mk&(x.ev.values>th)]
        if len(s)<30: print(f'  {lab:18s} EV>{th}: n={len(s)}'); continue
        print(f'  {lab:18s} EV>{th}: {fmt(both(s))}  avg odds {s.odds.mean():.2f}')
    s=x[mk&(x.ev.values>1.0)]
    if len(s): print('     what it picked (top families):',(s.sport.astype(str)+'/'+s.fam.astype(str)+'/'+s.side.astype(str)).value_counts().head(6).to_dict())
# same on train (in-sample, for contrast)
for th in (1.0,1.05):
    s=x[tr&(x.ev.values>th)&(x.odds.values<4)]; print(f'  (in-sample train, odds<4) EV>{th}: {fmt(both(s))}')
# does model's predicted edge order test returns? deciles of ev within odds<4
s=x[te&(x.odds.values<4)].copy(); s['q']=pd.qcut(s.ev,10,labels=False,duplicates='drop')
t=cl(s,['q']); t['ev']=s.groupby('q').ev.mean().values; print('\nTEST odds<4 by decile of model EV:'); print(t.assign(roi=(t.roi*100).round(2),se=(t.se*100).round(2),ev=t.ev.round(3))[['q','n','G','ev','roi','se']].to_string(index=False))
x[['p','pb']].to_parquet(D+'model_p.parquet')
