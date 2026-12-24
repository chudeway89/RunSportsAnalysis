# reverse_pairs.py: (a) do derivative markets carry information the main markets lack?
# (b) identical-payoff bets priced in two markets: which is cheaper?  (c) cost per unit of odds built, by price band and family
import pandas as pd, numpy as np
from scipy.stats import poisson
pd.set_option('display.width',240,'display.max_rows',300)
d=pd.read_parquet('fb.parquet',columns=['eid','mid','spec','desc','hp','odds','ret','res','day','h','a'])
fx=pd.read_parquet('fx.parquet')
def get(mid,spec,desc,col='hp',starts=False):
    s=d[(d.mid==mid)&(d.spec==spec)&(d.desc.str.startswith(desc) if starts else d.desc==desc)]
    return s.groupby('eid')[col].first()
def cl_reg(e,x,g):
    X=np.c_[np.ones(len(x)),x]; XtXi=np.linalg.inv(X.T@X); b=XtXi@X.T@e; u=e-X@b
    S=pd.DataFrame(X*u[:,None]).groupby(np.asarray(g)).sum().values; V=XtXi@(S.T@S)@XtXi; return b[1],np.sqrt(V[1,1])
print('=== (a) reverse test: (outcome - main hp) regressed on (derivative-implied p - main hp); b=1 means the derivative market is right, clustered by day ===')
yH=(fx.h>fx.a).astype(float); yA=(fx.h<fx.a).astype(float); yO=((fx.h+fx.a)>2.5).astype(float)
alts={}
alts['home win: Asian -0.5 home']=(yH,fx.Home,get('16','hcp=-0.5','Home',starts=True))
alts['home win: 1 - DC(draw or away)']=(yH,fx.Home,1-get('10','','Draw or Away'))
alts['away win: Asian +0.5 line, away -0.5']=(yA,fx.Away,get('16','hcp=0.5','Away',starts=True))
alts['home win given no draw: DNB home']=((yH)[(fx.h!=fx.a)],(fx.Home/(fx.Home+fx.Away)),get('11','','Home'))
# team totals -> lambdas -> over 2.5 and home win
ph=1-get('19','total=0.5','Under',starts=True); pa=1-get('20','total=0.5','Under',starts=True)
tt=pd.concat([ph.rename('ph'),pa.rename('pa')],axis=1).dropna(); tt=tt[(tt.ph<1)&(tt.pa<1)&(tt.ph>0)&(tt.pa>0)]
lh=-np.log(1-tt.ph); la=-np.log(1-tt.pa); k=np.arange(13)
M=poisson.pmf(k[None,:],lh.values[:,None])[:,:,None]*poisson.pmf(k[None,:],la.values[:,None])[:,None,:]
I,J=np.meshgrid(k,k,indexing='ij')
alts['over 2.5: from team-total 0.5 lines (Poisson)']=(yO,fx.pO,pd.Series((M*((I+J)>2)).sum((1,2)),index=tt.index))
alts['home win: from team-total 0.5 lines (Poisson)']=(yH,fx.Home,pd.Series((M*(I>J)).sum((1,2)),index=tt.index))
gg=get('29','','Yes')
alts['over 2.5: both-teams-to-score price']=(yO,fx.pO,gg)   # different event; tests whether BTTS adds information on totals
for nm,(y,main,alt) in alts.items():
    df=pd.concat([y.rename('y'),main.rename('m'),alt.rename('alt'),fx.day,fx.train],axis=1).dropna()
    df['x']=df.alt-df.m
    out=[]
    for lab,s in (('all',df),('test',df[~df.train.astype(bool)])):
        if 'both-teams' in nm:  # control for main, add alt as extra regressor
            X=np.c_[np.ones(len(s)),s.m,s.alt]; b=np.linalg.lstsq(X,s.y.values,rcond=None)[0]
            out.append(f'{lab}: n={len(s)} OLS y~main+alt: main {b[1]:.2f} alt {b[2]:.2f}')
        else:
            b,se=cl_reg((s.y-s.m).values,s.x.values,s.day.values); out.append(f'{lab}: n={len(s)} sd(alt-main)={s.x.std():.4f} b={b:.2f} se={se:.2f}')
    print(f'{nm:48s} | '+' | '.join(out))
print('\n=== (b) identical payoff, two markets, same fixture: odds A v odds B ===')
P=[('Home win: 1X2 v Asian -0.5',('1','','Home',0),('16','hcp=-0.5','Home',1)),
   ('Away win: 1X2 v Asian (home +0.5) away',('1','','Away',0),('16','hcp=0.5','Away',1)),
   ('Home or draw: Double chance v Asian +0.5',('10','','Home or Draw',0),('16','hcp=0.5','Home',1)),
   ('Draw or away: Double chance v Asian +0.5',('10','','Draw or Away',0),('16','hcp=-0.5','Away',1)),
   ('Home or draw: Double chance v 3-way hcp 1:0 home',('10','','Home or Draw',0),('14','hcp=1:0','Home',1)),
   ('Home, draw void: Draw no bet v Asian 0',('11','','Home',0),('16','hcp=0','Home',1)),
   ('Away, draw void: Draw no bet v Asian 0',('11','','Away',0),('16','hcp=0','Away',1)),
   ('Home by 2+: 3-way hcp 0:1 home v Asian -1.5',('14','hcp=0:1','Home',1),('16','hcp=-1.5','Home',1)),
   ('Both score: GG v Teams-to-score "Both"',('29','','Yes',0),('30','','Both teams',0)),
   ('Under 2.5: O/U v Goal bounds 0-2',('18','total=2.5','Under',1),('450001','','0-2',0)),
   ('Under 3.5: O/U v Goal bounds 0-3',('18','total=3.5','Under',1),('450001','','0-3',0)),
   ('Under 4.5: O/U v Goal bounds 0-4',('18','total=4.5','Under',1),('450001','','0-4',0)),
   ('Away fails to score: Home clean sheet v away Under 0.5',('31','','Yes',0),('20','total=0.5','Under',1)),
   ('Away scores: Home clean sheet No v away Over 0.5',('31','','No',0),('20','total=0.5','Over',1)),
   ('Home scores: Away clean sheet No v home Over 0.5',('32','','No',0),('19','total=0.5','Over',1)),
   ('Home scores 2+: home Over 1.5 v Goal bounds home 2-3+',('19','total=1.5','Over',1),('450002','','2-3+',0)),
   ('0-0: Under 0.5 v Teams-to-score None',('18','total=0.5','Under',1),('30','','None',0))]
rows=[]
for nm,A,B in P:
    a=get(A[0],A[1],A[2],'odds',bool(A[3])); b=get(B[0],B[1],B[2],'odds',bool(B[3])); x=pd.concat([a.rename('a'),b.rename('b')],axis=1).dropna()
    rows.append(dict(bet=nm,fixtures=len(x),odds_A=x.a.mean(),odds_B=x.b.mean(),A_higher=(x.a>x.b+1e-9).mean(),equal=((x.a-x.b).abs()<1e-9).mean(),B_higher=(x.b>x.a+1e-9).mean(),
        net_gain_B_over_A_pct=100*((x.b-x.a)/x.a).mean(), winnings_gain_pct=100*((x.b-x.a)/(x.a-1)).mean()))
print(pd.DataFrame(rows).round(3).to_string(index=False))
