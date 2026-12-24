# Tickets: actual wins v product-of-leg-probabilities; returns by leg count; price actually taken v board; December by day.
import pandas as pd,numpy as np,math,json
pd.set_option('display.width',250)
m=pd.read_pickle('legs_a.pkl'); M=pd.read_pickle('legs_m.pkl'); T=pd.read_pickle('tix.pkl')
print('ticket status',T.status.value_counts().to_dict()); S=T[T.status.isin(['WON','DEAD'])].copy(); print('settled',len(S),'| ret on winners:',S[S.status=='WON'].ret.describe()[['min','50%','max']].round(2).to_dict())
# December by day
d=m[m.day>='2026-12']; print(d.groupby('day').agg(n=('e','size'),win=('w','mean'),hp=('bhp','mean'),roi=('r','mean')).round(3).to_string())
from scipy import stats as ss
g=d.groupby('day').e.sum(); mu=d.e.mean(); se=math.sqrt(((d.e-mu).groupby(d.day).sum()**2).sum())/d.e.notna().sum()*math.sqrt(len(g)/(len(g)-1)); print('Dec edge %.3f se %.3f t %.2f, p with %d df = %.4f'%(mu,se,mu/se,len(g)-1,2*ss.t.sf(mu/se,len(g)-1)))
print('Dec owner share %.2f'%d.owner.mean(), d.groupby('cls').agg(n=('e','size'),e=('e','mean')).round(3).sort_values('n',ascending=False).head(8).to_string())
# price actually taken (legs first seen before kick-off, timestamped) v earliest board price
if 'seen_at' in m:
    p=m[m.seen_at.notna()&(m.seen_at<m.ko-3e5)&(m.odds>1)]
    print('\nlegs with a timestamped pre-kick-off ledger price:',len(p),'| our hp - board earliest hp: mean %+.4f median %+.4f | our odds/board odds median %.3f'%((p.hp-p.bhp).mean(),(p.hp-p.bhp).median(),(p.odds/p.bodds).median()))
    pe=((p.bres=='W')-p.hp)[p.dec]; print('  edge v price we took %+.2fpp | v board earliest %+.2fpp (n %d)'%(100*pe.mean(),100*p.e.mean(),p.dec.sum()))
    if 'close_hp' in p: q=p[p.close_hp.notna()]; print('  closing line: n',len(q),'mean close hp - our hp %+.4f'%(q.close_hp-q.hp).mean(),'share moved our way %.2f'%((q.close_hp>q.hp).mean()))
# ticket-level
# REPAIR: 13 winners have ret missing or 0.0 in the ledger (bookkeeping bug). Use the odds in the label, else product of leg odds.
import re
def lab_odds(l):
    g=re.search(r'(\d+\.\d+)x',l) or re.search(r'\((\d\.\d+)\)',l); return float(g.group(1)) if g else None
po=M.assign(o=M.bodds.fillna(M.odds).where(M.bres.fillna(M.res)!='V',1.0)).groupby('first_code').o.prod()
S['ret_raw']=S.ret
fix=(S.status=='WON')&~(S.ret>0)
S.loc[fix,'ret']=[lab_odds(r.label) or po.get(r.code,float('nan')) for r in S[fix].itertuples()]
print('repaired winner returns:',S[fix][['code','label','legs','ret']].to_string()); print('ledger return total raw %.1f -> repaired %.1f'%(S.ret_raw.fillna(0).sum(),S.ret.fillna(0).sum()))
S['lablegs']=S.label.str.extract(r'(\d+)[ -]?legs?',flags=re.I)[0].astype(float)
bad=S[S.lablegs.notna()&(S.lablegs!=S.legs)]; print('tickets whose label leg count differs from the ledger leg count:',len(bad),'| of which WON:',bad[bad.status=='WON'][['code','label','legs','ret']].to_string())
M['lnhp']=np.log(M.bhp.where(M.bres!='V',1.0))        # void leg = factor 1
k=M.groupby('first_code').agg(known=('key','size'),matched=('bodds',lambda s:s.notna().sum()),slh=('lnhp','sum'),mlh=('lnhp','mean'),bwin=('bres',lambda s:(s.dropna()!='L').all())).reset_index().rename(columns={'first_code':'code'})
S=S.merge(k,on='code',how='left').fillna({'known':0,'matched':0})
pool=M[M.bodds.notna()].groupby('posted').lnhp.mean(); allm=M.lnhp.mean()
def pexp(r):
    if r.legs>0 and r.matched==r.legs: return math.exp(r.slh),'exact'
    if r.matched>=max(3,0.5*r.legs): return math.exp(r.mlh*r.legs),'own-legs mean'
    return math.exp(pool.get(r.day,allm)*r.legs),'day/all pool'
S[['p','how']]=S.apply(lambda r:pd.Series(pexp(r)),axis=1); S['won']=(S.status=='WON').astype(float)
S['grp']=pd.cut(S.legs,[0,3,6,12,999],labels=['1-3','4-6','7-12','13+'])
print('\nhow expected p was built:',S.how.value_counts().to_dict())
def row(d):
    n=len(d); a=d.won.sum(); e=d.p.sum(); v=(d.p*(1-d.p)).sum()
    # day-clustered se of (won-p)
    x=d.won-d.p; s=x.groupby(d.day).sum(); se=math.sqrt((s**2).sum()) if len(s)>1 else float('nan')
    return dict(tickets=n,days=d.day.nunique(),wins=int(a),expected=round(e,1),ratio=round(a/e,2) if e>0.05 else None,z_indep=round((a-e)/math.sqrt(v),2) if v>0 else None,z_dayclust=round((a-e)/se,2) if se else None,
                staked=n,returned=round(d.ret.fillna(0).sum(),1),roi=round(100*(d.ret.fillna(0).sum()/n-1),1),med_legs=d.legs.median())
print(pd.DataFrame([dict(grp=g,**row(d)) for g,d in list(S.groupby('grp',observed=True))+[('ALL',S)]]).to_string(index=False))
E=S[S.how=='exact']; print('\nexact tickets only (every leg on the board):'); print(pd.DataFrame([dict(grp=g,**row(d)) for g,d in list(E.groupby('grp',observed=True))+[('ALL',E)] if len(d)]).to_string(index=False))
print('exact tickets: board-recomputed win agrees with ledger status on',int((E.bwin==(E.status=='WON')).sum()),'of',len(E))
# excluding top-odds winners: concentration of return
w=S[S.status=='WON'].sort_values('ret',ascending=False); print('\nwinners: n',len(w),'total returned',round(w.ret.sum(),1),'| top 3:',w.ret.head(3).round(1).tolist(),'| legs of winners:',w.legs.describe()[['min','50%','max']].to_dict())
# flat singles on the same legs, grouped by the leg-count group of the leg's first ticket
m['grp']=pd.cut(m.tlegs,[0,3,6,12,999],labels=['1-3','4-6','7-12','13+'])
def cl(x,g):
    mu=x.mean(); s=(x-mu).groupby(g).sum(); return mu,math.sqrt((s**2).sum())/len(x)
for g,dd in list(m.groupby('grp',observed=True))+[('ALL',m)]:
    mu,se=cl(dd.r,dd.day); print(f'singles on legs first seen on {g} tickets: n {len(dd)} roi {100*mu:+.1f}% +-{200*se:.1f} (2se)')
# who built winners
S['owner']=S.label.str.contains(r'user|trim|edit|rm-|from',case=False)
print(S.groupby(['owner','grp'],observed=True).agg(n=('won','size'),wins=('won','sum'),exp=('p','sum'),ret=('ret',lambda s:s.fillna(0).sum())).round(1).to_string())
S['trim']=S.label.str.contains(r'trim|rm-',case=False); print('trims:',S[S.trim].agg({'won':['size','sum'],'p':'sum','ret':'sum'}).round(1).to_dict())
S['mon']=S.day.str[:7]; print(S.groupby('mon').agg(n=('won','size'),wins=('won','sum'),exp=('p','sum'),ret=('ret',lambda s:s.fillna(0).sum())).round(1).to_string())
