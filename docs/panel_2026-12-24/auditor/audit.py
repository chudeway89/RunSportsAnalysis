# Independent audit of our legs v the unselected board. Run prep.py first. Clusters by kick-off day.
import pandas as pd,numpy as np,re,math
from scipy import stats as ss
pd.set_option('display.width',250)
M=pd.read_pickle('legs_m.pkl'); m=M[M.bodds.notna()].copy()
m['w']=(m.bres=='W').astype(float); m['dec']=m.bres.isin(['W','L'])
m['e']=np.where(m.dec,m.w-m.bhp,np.nan)           # win minus bookmaker probability (decided legs)
m['r']=m.bret-1                                    # single-stake profit, voids = 0
m['dr0']=m.bret-m.c_ret; m['dr']=m.bret-m.m_ret                             # v matched control return
m['de']=m.e-m.m_e                                  # v matched control (win-hp)
def cl(x,g):
    ok=x.notna(); x=x[ok]; g=g[ok]; n=len(x)
    if n==0: return np.nan,np.nan
    mu=x.mean(); s=(x-mu).groupby(g).sum(); k=len(s)
    return mu, math.sqrt((s**2).sum())/n*math.sqrt(k/(k-1)) if k>1 else np.nan
def st(d):
    e,es=cl(d.e,d.day); r,rs=cl(d.r,d.day); dr,drs=cl(d.dr,d.day); de,des=cl(d.de,d.day)
    return dict(n=len(d),fix=d.eid.nunique(),days=d.day.nunique(),win=100*d.w[d.dec].mean(),hp=100*d.bhp[d.dec].mean(),
        edge=100*e,edge_se=100*es,t=e/es if es else np.nan,roi=100*r,roi_se=100*rs,ctl_roi=100*(d.m_ret.mean()-1),
        vs_ctl=100*dr,vs_se=100*drs,t_ctl=dr/drs if drs else np.nan,de=100*de,de_t=de/des if des else np.nan)
print('mean odds*hp: our legs %.4f | same sport/day/odds-band control (any market) ret %.4f | same-market control mg %.4f'%((m.bodds*m.bhp).mean(),m.c_ret.mean(),m.m_mg.mean()))
def tab(groups,title,minn=40):
    rows=[]
    for name,d in groups:
        if len(d)>=minn: rows.append(dict(cls=name,**st(d)))
    t=pd.DataFrame(rows).round(2); print('\n##',title); print(t.to_string(index=False)); return t
print('ALL ledger legs',len(M),'| matched',len(m),'| decided on board',int(m.dec.sum()),'| void',int((m.bres=='V').sum()))
# 1 matching bias
D=M[M.res.isin(['W','L'])]
for nm,d in (('matched',D[D.bodds.notna()]),('unmatched',D[D.bodds.isna()])): print(nm,len(d),'ledger win %.1f%%'%(100*(d.res=='W').mean()),'median ledger odds %.2f'%d.odds.median(),'mean ledger hp %.3f'%d.hp.mean())
print('unmatched by month',M[M.bodds.isna()].posted.str[:7].value_counts().to_dict())
x=m[m.res.isin(['W','L','V'])]; print('ledger v board result disagreements:',int((x.res!=x.bres).sum()),'of',len(x))
tab([('all matched',m),('ledger-settled (W/L/V)',m[m.res.notna()]),('ledger blank, settled by board',m[m.res.isna()]),
     ('blank & ticket DEAD',m[m.res.isna()&(m.tstatus=='DEAD')])],'1. All matched legs and the unsettled ones')
# price taken v board price, legs with a trustworthy own price (seen before KO, not late, sane overround)
c=m[(m.odds>1)&(m.hp*m.odds).between(0.88,1.0)&(m.get('late')!=True)]
print('ledger price sane on',len(c),'| median ledger odds/board odds %.3f'%(c.odds/c.bodds).median(),'| mean ledger hp - board hp %.4f'%(c.hp-c.bhp).mean())
c2=m[~m.index.isin(c.index)]; print('ledger price NOT sane on',len(c2),'-> board says:',{k:round(v,2) for k,v in st(c2).items() if k in('n','win','hp','edge','t','roi')})
print('   sane-price legs, board price:',{k:round(v,2) for k,v in st(c).items() if k in('n','win','hp','edge','t','roi')})
c=c.copy(); c['lede']=(c.bres=='W')-c.hp; print('   sane-price legs, LEDGER price (the old method): edge %.2fpp'%(100*c.lede[c.dec].mean()))
# 2 breakdowns
bands=[('<1.30',1,1.3),('1.30-1.59',1.3,1.6),('1.60-2.19',1.6,2.2),('2.20-3.99',2.2,4),('4.00+',4,1e9)]
tests=[]
tests.append(tab([(b,m[(m.bodds>=lo)&(m.bodds<hi)]) for b,lo,hi in bands],'2a. by board odds band').assign(fam='band'))
tests.append(tab([(k,d) for k,d in m.groupby(m.day.str[:7])],'2b. by month of kick-off').assign(fam='month'))
tests.append(tab([('owner codes',m[m.owner]),('analyst built',m[~m.owner])],'2c. who chose (first ticket label)').assign(fam='who'))
tests.append(tab([('owner <2.2',m[m.owner&(m.bodds<2.2)]),('analyst <2.2',m[~m.owner&(m.bodds<2.2)]),('owner >=2.2',m[m.owner&(m.bodds>=2.2)]),('analyst >=2.2',m[~m.owner&(m.bodds>=2.2)])],'2c2. who x price').assign(fam='who2'))
def kls(r):
    s,mid,d,sp=r.bsport,str(r.mid),str(r.desc),str(r.spec)
    if s=='ice hockey': return 'hockey (all)'
    if s=='basketball': return {'223':'bball spread','225':'bball total','219':'bball moneyline','227':'bball team total','228':'bball team total'}.get(mid,'bball other')
    if s!='football': return 'other sport'
    if mid=='18':
        if d.startswith('Under'): return 'fb Under'
        try: ln=float(sp.split('=')[-1])
        except: ln=0.5
        return 'fb Over integer' if ln%1==0 else ('fb Over 0.5/1.5' if ln<=1.5 else 'fb Over 2.5+')
    if mid in('19','20'): return 'fb team total'
    if mid=='16':
        g=re.search(r'\(([-+]?[\d.]+)\)',d); h=float(g.group(1)) if g else 0
        return 'fb AH catch (+)' if h>0 else 'fb AH give (-/0)'
    if mid=='1': return 'fb 1X2 result'
    if mid=='11': return 'fb draw no bet'
    if mid=='10': return 'fb DC home-or-away' if d=='Home or Away' else 'fb DC with draw'
    if mid in('854','858'): return 'fb side-or-over combo'
    if mid in('90','68'): return 'fb half totals'
    if mid in('166','900300','900301'): return 'fb corners'
    return 'fb other'
m['cls']=m.apply(kls,axis=1)
T3=tab([(k,d) for k,d in m.groupby('cls')],'2d. by market class',minn=30); tests.append(T3.assign(fam='class'))
m['short']=m.tlegs<=6
tests.append(tab([('first ticket <=6 legs',m[m.short]),('first ticket 7-12',m[(m.tlegs>6)&(m.tlegs<=12)]),('first ticket 13+',m[m.tlegs>12])],'2e. by ticket type').assign(fam='shape'))
A=pd.concat(tests); A=A[A.t_ctl.notna()].copy(); A['p']=2*ss.norm.sf(A.t_ctl.abs()); A=A.sort_values('p'); N=len(A)
A['bh']=(A.p*N/np.arange(1,N+1)).iloc[::-1].cummin().iloc[::-1].clip(upper=1); A['bonf']=(A.p*N).clip(upper=1)
print('\n## multiple testing:',N,'slices tested v control return'); print(A[['fam','cls','n','days','vs_ctl','vs_se','t_ctl','p','bh','bonf']].round(3).head(14).to_string(index=False))
# time split for anything nominally positive
tr=m[m.day<='2026-11-15']; te=m[m.day>'2026-11-15']
print('\n## train (to 15 Nov) / test (after) on classes'); 
for k in T3.cls:
    a,b=tr[tr.cls==k],te[te.cls==k]
    if len(a)>=25 and len(b)>=25:
        sa,sb=st(a),st(b); print(f"{k:24} train n {sa['n']:4} vs_ctl {sa['vs_ctl']:+6.1f} (t {sa['t_ctl']:+.1f}) | test n {sb['n']:4} vs_ctl {sb['vs_ctl']:+6.1f} (t {sb['t_ctl']:+.1f})")
for nm,d in (('ALL',m),('<2.2',m[m.bodds<2.2]),('1.30-2.19',m[(m.bodds>=1.3)&(m.bodds<2.2)])):
    sa,sb=st(d[d.day<='2026-11-15']),st(d[d.day>'2026-11-15']); print(f"{nm:10} train n {sa['n']} edge {sa['edge']:+.2f} t {sa['t']:+.1f} roi {sa['roi']:+.1f} vs_ctl {sa['vs_ctl']:+.1f} | test n {sb['n']} edge {sb['edge']:+.2f} t {sb['t']:+.1f} roi {sb['roi']:+.1f} vs_ctl {sb['vs_ctl']:+.1f}")
tab([('<2.2 all',m[m.bodds<2.2]),('1.20-2.19',m[(m.bodds>=1.2)&(m.bodds<2.2)]),('>=2.2',m[m.bodds>=2.2])],'headline price ranges')
m.to_pickle('legs_a.pkl')
