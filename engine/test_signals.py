# Do shots on target, xG, home/away splits, half splits, fouls and referees add anything to the bookmaker's price?
# Ideas 14-18 in papertrade/IDEAS.md (registered before the first run).  Data: football-data CSVs (fd_fetch.sh).
# Every feature uses only matches played BEFORE the match being predicted.  Usage: python3 test_signals.py
import csv,glob,math,collections,datetime as dt,os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
num=lambda x:float(x) if x not in(None,'') else None
def load():
    R=[]
    for f in sorted(glob.glob('fdcsv/*_2*.csv')):
        lg,s=os.path.basename(f)[:-4].split('_')
        for r in csv.DictReader(open(f,encoding='utf-8-sig',errors='ignore')):
            if not r.get('FTHG') or not r.get('HomeTeam'): continue
            try: d=dt.datetime.strptime(r['Date'],'%d/%m/%Y' if len(r['Date'])==10 else '%d/%m/%y')
            except ValueError: continue
            g=lambda k:num(r.get(k))
            R.append(dict(lg=lg,s=s,d=d,h=r['HomeTeam'],a=r['AwayTeam'],hg=g('FTHG'),ag=g('FTAG'),h1=g('HTHG'),a1=g('HTAG'),hs=g('HST'),as_=g('AST'),
              hx=g('HxG'),ax=g('AxG'),hf=g('HF'),af=g('AF'),cards=None if g('HY') is None or g('AY') is None else g('HY')+g('AY'),ref=(r.get('Referee') or '').strip() or None,
              o=[g('AvgH'),g('AvgD'),g('AvgA')],c=[g('AvgCH'),g('AvgCD'),g('AvgCA')],t=[g('Avg>2.5'),g('Avg<2.5')],tc=[g('AvgC>2.5'),g('AvgC<2.5')]))
    R.sort(key=lambda r:r['d']); return R
def devig(o):
    if any(x is None or x<=1 for x in o): return None
    q=[1/x for x in o]; s=sum(q); return [x/s for x in q]
logit=lambda p:math.log(p/(1-p)); sig=lambda x:1/(1+np.exp(-x))
def features(R,k=10):
    """Adds r['x'] = dict of features built from earlier matches only."""
    T=collections.defaultdict(list); lgG=collections.defaultdict(lambda:[0.0,0.0]); lgH=collections.defaultdict(lambda:[0.0,0.0]); Rf=collections.defaultdict(list); lgC=collections.defaultdict(list)
    i=0
    while i<len(R):
        j=i
        while j<len(R) and R[j]['d']==R[i]['d']: j+=1
        for r in R[i:j]:                                         # features first, for the whole day ...
            x={}; H=T[(r['lg'],r['h'])]; A=T[(r['lg'],r['a'])]; hh=H[-k:]; aa=A[-k:]
            conv=lgG[r['lg']][0]/max(lgG[r['lg']][1],1)
            m=lambda L,f:sum(f(g) for g in L)/len(L)
            if len(hh)>=8 and len(aa)>=8:
                if all(g['sf'] is not None for g in hh+aa) and lgG[r['lg']][1]>300:
                    lf=lambda g:g['sf']*conv-g['gf']; la=lambda g:g['sa']*conv-g['ga']       # + = created more than scored / conceded less than deserved
                    x['sot_sup']=(m(hh,lf)-m(hh,la))-(m(aa,lf)-m(aa,la)); x['sot_tot']=m(hh,lf)+m(hh,la)+m(aa,lf)+m(aa,la)
                if all(g['xf'] is not None for g in hh+aa):
                    lf=lambda g:g['xf']-g['gf']; la=lambda g:g['xa']-g['ga']
                    x['xg_sup']=(m(hh,lf)-m(hh,la))-(m(aa,lf)-m(aa,la)); x['xg_tot']=m(hh,lf)+m(hh,la)+m(aa,lf)+m(aa,la)
                hv=[g for g in H if g['home']][-8:]; av=[g for g in A if not g['home']][-8:]
                if len(hv)>=6 and len(av)>=6 and len(H)>=16 and len(A)>=16:
                    gd=lambda g:g['gf']-g['ga']; x['ven_sup']=(m(hv,gd)-m(H[-16:],gd))-(m(av,gd)-m(A[-16:],gd))
                    tg=lambda g:g['gf']+g['ga']; x['ven_tot']=(m(hv,tg)-m(H[-16:],tg))+(m(av,tg)-m(A[-16:],tg))
                h20=[g for g in H[-20:] if g['t1'] is not None]; a20=[g for g in A[-20:] if g['t1'] is not None]
                if len(h20)>=12 and len(a20)>=12 and lgH[r['lg']][1]>300:
                    s1=lambda L:(sum(g['t1'] for g in L)+8*lgH[r['lg']][0]/lgH[r['lg']][1])/(sum(g['gf']+g['ga'] for g in L)+8)
                    x['h1share']=s1(h20)+s1(a20)-2*lgH[r['lg']][0]/lgH[r['lg']][1]
                if len(lgC[r['lg']])>150 and all(g['cards'] is not None and g['ff'] is not None for g in hh+aa):
                    b=sum(c for c,_ in lgC[r['lg']][-400:])/len(lgC[r['lg']][-400:]); bf=sum(f for _,f in lgC[r['lg']][-400:])/len(lgC[r['lg']][-400:])
                    x['c_base']=b; x['c_team']=(m(hh,lambda g:g['cards'])+m(aa,lambda g:g['cards']))/2-b; x['c_foul']=(m(hh,lambda g:g['ff'])+m(aa,lambda g:g['ff']))/2-bf
                    q=Rf[(r['ref'])] if r['ref'] else []
                    if len(q)>=8: x['c_ref']=(sum(q[-30:])-b*len(q[-30:]))/(len(q[-30:])+10)
            r['x']=x
        for r in R[i:j]:                                         # ... then learn from the day's results
            tot=r['hg']+r['ag']; t1=None if r['h1'] is None else r['h1']+r['a1']; ff=None if r['hf'] is None or r['af'] is None else r['hf']+r['af']
            T[(r['lg'],r['h'])].append(dict(home=1,gf=r['hg'],ga=r['ag'],sf=r['hs'],sa=r['as_'],xf=r['hx'],xa=r['ax'],t1=t1,cards=r['cards'],ff=ff))
            T[(r['lg'],r['a'])].append(dict(home=0,gf=r['ag'],ga=r['hg'],sf=r['as_'],sa=r['hs'],xf=r['ax'],xa=r['hx'],t1=t1,cards=r['cards'],ff=ff))
            if r['hs'] is not None and r['as_'] is not None: lgG[r['lg']][0]+=tot; lgG[r['lg']][1]+=r['hs']+r['as_']
            if t1 is not None: lgH[r['lg']][0]+=t1; lgH[r['lg']][1]+=tot
            if r['cards'] is not None and ff is not None:
                lgC[r['lg']].append((r['cards'],ff))
                if r['ref']: Rf[r['ref']].append(r['cards'])
        i=j
    return R
def fit(X,off,y,it=30):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=sig(off+X@b); g=X.T@(y-p); H=(X*(p*(1-p))[:,None]).T@X+1e-9*np.eye(len(b)); s=np.linalg.solve(H,g); b+=s
        if abs(s).max()<1e-9: break
    return b,np.linalg.inv(H)
def z_day(X,off,y,b,Hi,days):
    e=(y-sig(off+X@b))[:,None]*X; S=np.zeros((X.shape[1],)*2)
    for d in set(days): v=e[days==d].sum(0); S+=np.outer(v,v)
    V=Hi@S@Hi; return b/np.sqrt(np.diag(V))
def ll(p,y): p=np.clip(p,1e-6,1-1e-6); return -(y*np.log(p)+(1-y)*np.log(1-p))
def cse(v,days):
    m=v.mean(); return m,math.sqrt(sum(((v[days==d]-m).sum())**2 for d in set(days)))/len(v)
def test(name,rows,tr,te):
    """rows: (x, offset p, won, odds or None, day)."""
    A=np.array([[r[0],r[1],r[2],r[3] or 0] for r in rows],float); D=np.array([r[4].toordinal() for r in rows]); a=np.array([tr(r[4]) for r in rows]); b=np.array([te(r[4]) for r in rows])
    if a.sum()<300 or b.sum()<200: print(f'{name:34} too few ({a.sum()}/{b.sum()})'); return
    mu,sd=A[a,0].mean(),A[a,0].std(); X=np.c_[np.ones(len(A)),(A[:,0]-mu)/sd]; off=np.log(A[:,1]/(1-A[:,1]))
    w,Hi=fit(X[a],off[a],A[a,2]); z=z_day(X[a],off[a],A[a,2],w,Hi,D[a])[1]; w2,H2=fit(X[b],off[b],A[b,2]); z2=z_day(X[b],off[b],A[b,2],w2,H2,D[b])[1]
    w0,_=fit(X[a][:,:1],off[a],A[a,2]); p0=sig(off[b]+w0[0]); p1=sig(off[b]+X[b]@w); dm,ds=cse(ll(p1,A[b,2])-ll(p0,A[b,2]),D[b])
    s=f'{name:34} n {a.sum():6}/{b.sum():5} | past b {w[1]:+.3f} z {z:+.1f} | now b {w2[1]:+.3f} z {z2:+.1f} | dLogLoss {dm*1e4:+6.1f} +-{2*ds*1e4:4.1f} e-4'
    if rows[0][3]:
        allpl=np.where(A[b,2]==1,A[b,3]-1,-1.0); n=max(30,int(.1*b.sum())); top=np.argsort(-(p1-p0))[:n]        # the tenth of bets the signal likes most
        r,se=cse(allpl[top],D[b][top]); s+=f' | all bets {100*allpl.mean():+.1f}% | top tenth by signal {100*r:+.1f}% +-{200*se:.1f}'
    print(s)
def main():
    R=features(load()); C=dt.datetime(2026,7,1); N=dt.datetime(2026,11,15)
    past=(lambda d:d<C); now=(lambda d:d>=C); xa=(lambda d:C<=d<N); xb=(lambda d:d>=N)
    print(len(R),'matches',R[0]['d'].date(),R[-1]['d'].date())
    def rows(f,kind,price='o'):
        out=[]
        for r in R:
            v=r['x'].get(f)
            if v is None: continue
            if kind in('H','A'):
                q=devig(r['o' if price=='o' else 'c']); i=0 if kind=='H' else 2
                if q: out.append((v,q[i],float(r['hg']>r['ag'] if kind=='H' else r['ag']>r['hg']),r['o' if price=='o' else 'c'][i],r['d']))
            else:
                o=r['t' if price=='o' else 'tc']; q=devig(o); i=0 if kind=='O' else 1
                if q: out.append((v,q[i],float((r['hg']+r['ag']>2.5)==(kind=='O')),o[i],r['d']))
        return out
    for pr,lab in (('o','OPENING price'),('c','CLOSING price')):
        print('\n==',lab)
        for f,nm,a,b in (('sot','SoT luck',past,now),('xg','xG luck',xa,xb),('ven','home/away split',past,now)):
            for kind,s in (('H','sup'),('A','sup'),('O','tot'),('U','tot')): test(f'{nm} -> '+{'H':'home win','A':'away win','O':'over 2.5','U':'under 2.5'}[kind],rows(f'{f}_{s}',kind,pr),a,b)
    print('\n== HALVES, offset = what the full-match over 2.5 price implies (Poisson, league share)')
    share=collections.defaultdict(lambda:[0.0,0.0]); H={k:[] for k in('1H over 0.5','1H over 1.5','2H over 1.5')}
    for r in R:
        q=devig(r['t']); s=share[r['lg']]
        if q and r['h1'] is not None and 'h1share' in r['x'] and s[1]>300:
            lo,hi=.3,7
            for _ in range(40):
                m=(lo+hi)/2; pu=math.exp(-m)*(1+m+m*m/2); lo,hi=(m,hi) if 1-pu<q[0] else (lo,m)
            l1=m*s[0]/s[1]; l2=m-l1; t1=r['h1']+r['a1']; t2=r['hg']+r['ag']-t1; v=r['x']['h1share']
            H['1H over 0.5'].append((v,1-math.exp(-l1),float(t1>0),None,r['d'])); H['1H over 1.5'].append((v,1-math.exp(-l1)*(1+l1),float(t1>1),None,r['d'])); H['2H over 1.5'].append((v,1-math.exp(-l2)*(1+l2),float(t2>1),None,r['d']))
        if r['h1'] is not None: s[0]+=r['h1']+r['a1']; s[1]+=r['hg']+r['ag']
    for k,v in H.items(): test('1H goal share -> '+k,v,past,now)
    print('\n== CARDS: Poisson regression on total cards, past seasons -> this season')
    Q=[r for r in R if r['cards'] is not None and 'c_team' in r['x'] and 'c_ref' in r['x']]
    a=np.array([past(r['d']) for r in Q]); y=np.array([r['cards'] for r in Q]); D=np.array([r['d'].toordinal() for r in Q]); base=np.array([r['x']['c_base'] for r in Q])
    print('matches with a referee record:',a.sum(),(~a).sum()); ref=None
    from math import lgamma
    for nm,cols in (('league average',[]),('+ team cards',['c_team']),('+ team cards + fouls',['c_team','c_foul']),('+ team cards + referee',['c_team','c_ref']),('+ all',['c_team','c_foul','c_ref'])):
        X=np.array([[1.0]+[r['x'][c] for c in cols] for r in Q]); b=np.zeros(X.shape[1])
        for _ in range(40): mu=base*np.exp(X@b); b+=np.linalg.solve((X[a]*mu[a][:,None]).T@X[a],X[a].T@(y[a]-mu[a]))
        mu=base*np.exp(X@b); d=max(((y[a]-mu[a])**2/mu[a]).mean(),1.0); se=np.sqrt(np.diag(np.linalg.inv((X[a]*mu[a][:,None]).T@X[a]))*d)
        P=lambda L:1-np.array([sum(math.exp(-m+k*math.log(m)-lgamma(k+1)) for k in range(int(L)+1)) for m in mu[~a]])
        l=sum(ll(P(L),(y[~a]>L).astype(float)) for L in (2.5,3.5,4.5))/3
        ref=l if ref is None and nm=='+ team cards' else ref
        ex='' if ref is None or nm=='+ team cards' else '  vs team cards %+.1f +-%.1f e-4'%tuple(1e4*q*(1,2)[i] for i,q in enumerate(cse(l-ref,D[~a])))
        print(f'{nm:26} logloss {l.mean():.4f}{ex}  z '+' '.join(f'{c}={v:+.1f}' for c,v in zip(cols,(b/se)[1:])))
if __name__=='__main__': main()
