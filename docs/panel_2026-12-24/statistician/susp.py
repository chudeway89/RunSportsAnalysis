from lib import *
x=load(['ei','di','sport','mid','fam','side','hcp','line','band','train','wkend','tier','country','bgroup','lgg','favtype','favrel','odds','hp','ret','win','void','lg2'])
F=x.sport=='football'; B=x.sport=='basketball'; H=x.sport=='ice hockey'
def diff(a,b,lab):
    ra,rb=both(a),both(b); dd=ra['d']-rb['d']; se=np.hypot(ra['dse'],rb['dse']); dr=ra['roi']-rb['roi']; sr=np.hypot(ra['se'],rb['se'])
    print(f"    DIFF {lab}: win-hp {dd*100:+.2f}pp (t={dd/se:+.1f}); ROI {dr*100:+.1f}% (t={dr/sr:+.1f})")
print('=== (a) football Unders (market 18)')
u=x[F&(x.mid==18)&(x.side=='under')]; o=x[F&(x.mid==18)&(x.side=='over')]
tri(u,'Under, all lines'); tri(o,'Over, all lines'); tri(u[u.line==2.5],'Under 2.5 only'); tri(u[u.odds<2.2],'Under, odds<2.2'); tri(o[o.odds<2.2],'Over, odds<2.2')
UB=['Norway','Switzerland','Netherlands','Germany','Denmark','USA','China']
tri(u[u.country.isin(UB)&(u.line==2.5)],'Under 2.5, engine UBIAS countries'); tri(u[u.country.isin(UB)],'Under all lines, UBIAS countries')
tri(o[o.country.isin(UB)&(o.line==2.5)],'Over 2.5, UBIAS countries')
for c in UB: 
    y=u[(u.country==c)&(u.line==2.5)]; r=both(y) if len(y)>20 else None
    if r: print(f"     {c:12s} U2.5 all: {fmt(r)}")
# reliability by league and by country: under 2.5 win-hp train v test
for key,mn in (('lg2',25),('country',40)):
    y=u[u.line==2.5]; t=cl(y,[key,'train']); a=t[t.train==1].merge(t[t.train==0],on=key,suffixes=('_tr','_te')); a=a[(a.G_tr>=mn)&(a.G_te>=mn)]
    w=1/(a.dse_tr**2+a.dse_te**2); r=np.cov(a.d_tr,a.d_te,aweights=w)[0,1]/np.sqrt(np.cov(a.d_tr,a.d_tr,aweights=w)[0,1]*np.cov(a.d_te,a.d_te,aweights=w)[0,1])
    neg=a[a.dt_tr<=-1.5]; pos=a[a.dt_tr>=1.5]
    print(f"   by {key} (>= {mn} fixtures each period): {len(a)} units; train-v-test corr of Under2.5 (win-hp) = {r:+.3f}")
    print(f"      units with train t<=-1.5 (Under over-rated): {len(neg)}; their test win-hp mean {(np.average(neg.d_te,weights=neg.n_te)*100 if len(neg) else float('nan')):+.2f}pp ; sign repeats in {(neg.d_te<0).sum()}/{len(neg)}")
    print(f"      units with train t>=+1.5 (Under under-rated): {len(pos)}; their test win-hp mean {(np.average(pos.d_te,weights=pos.n_te)*100 if len(pos) else float('nan')):+.2f}pp ; sign repeats in {(pos.d_te>0).sum()}/{len(pos)}")
    # dispersion test: chi-square of league z-scores over full sample
    t2=cl(y,[key]); t2=t2[t2.G>=50]; chi=(t2.dt**2).sum(); print(f"      full-sample heterogeneity: {len(t2)} units, sum z^2={chi:.0f} (expect {len(t2)} if no league effect), p={1-stats.chi2.cdf(chi,len(t2)):.3f}")
tri(u[u.lgg=='hi'],'Under, league avg goals so far >2.9'); tri(u[u.lgg=='lo'],'Under, league avg goals so far <2.5'); tri(o[o.lgg=='hi'],'Over, league avg >2.9'); tri(o[o.lgg=='lo'],'Over, league avg <2.5')
print('\n=== (b) football 1X2 favourite: home fav v away fav')
r=x[F&(x.mid==1)]; fav=r[r.favrel=='fav']; dog=r[r.favrel=='dog']
tri(fav[fav.favtype.str.startswith('HF')],'home favourite to win'); tri(fav[fav.favtype.str.startswith('AF')],'away favourite to win')
tri(fav[fav.favtype=='HF_strong'],'home fav strong (hp>=.55)'); tri(fav[fav.favtype=='AF_strong'],'away fav strong (hp>=.55)')
tri(dog[dog.favtype.str.startswith('HF')],'away underdog to win'); tri(dog[dog.favtype.str.startswith('AF')],'home underdog to win')
for nm,m in (('train',1),('test',0)): diff(fav[(fav.train==m)&fav.favtype.str.startswith('AF')],fav[(fav.train==m)&fav.favtype.str.startswith('HF')],f'away-fav minus home-fav {nm}')
diff(fav[fav.favtype.str.startswith('AF')],fav[fav.favtype.str.startswith('HF')],'away-fav minus home-fav ALL')
print('\n=== (c) draws')
tri(r[r.side=='draw'],'football 1X2 draw'); tri(r[(r.side=='draw')&(r.odds<3.4)],'football draw, odds<3.4'); tri(x[H&(x.mid==1)&(x.side=='draw')],'hockey regulation draw')
tri(x[F&(x.mid==60)&(x.side=='draw')],'football 1st-half draw'); tri(x[F&(x.mid==10)&(x.side=='12')],'football DC Home-or-Away (anti-draw)')
print('\n=== (d) first-half markets, away side, top leagues (TAPE sec.5)')
top=x.tier=='top'
D4={'1H away total Over (70)':(x.mid==70)&(x.side=='over_a'),'1H 1X2 Away (60)':(x.mid==60)&(x.side=='away'),'1H AH away level (66)':(x.mid==66)&(x.side=='away')&(x.hcp==0),'1H home clean sheet No (76)':(x.mid==76)&(x.side=='no_h')}
allm=np.zeros(len(x),bool)
for k,m in D4.items(): tri(x[F&top&m],k+' TOP'); allm|=m.values
tri(x[F&top&allm],'the 4 slices pooled, TOP leagues'); tri(x[F&~top&allm],'same 4 slices, NON-top leagues')
tb=x[F&top&(((x.mid==70)&(x.side=='over_a')&(x.band=='b2'))|((x.mid==60)&(x.side=='away')&(x.band=='b3'))|((x.mid==66)&(x.side=='away')&(x.hcp==0)&(x.band=='b2'))|((x.mid==76)&(x.side=='no_h')&(x.band=='b2')))]
tri(tb,'exact TAPE slices (with odds bands)')
tri(x[F&top&(x.mid==69)&(x.side=='over_h')],'mirror: 1H HOME total Over, TOP'); tri(x[F&top&(x.mid==60)&(x.side=='home')],'mirror: 1H 1X2 Home, TOP')
tri(x[F&top&(x.mid==20)&(x.side=='over_a')],'full-time away total Over, TOP'); tri(x[F&top&(x.mid==1)&(x.side=='away')],'full-time 1X2 Away, TOP')
print('\n=== (e) team-total Overs')
tt=x[(x.fam=='teamtot')]
for s in ['football','basketball','ice hockey']:
    y=tt[tt.sport==s]; tri(y[y.side.str.startswith('over')],s+' team-total Over'); tri(y[y.side.str.startswith('under')],s+' team-total Under')
    tri(y[y.side.str.startswith('over')&(y.odds<2.2)],s+' team-total Over odds<2.2'); tri(y[y.side.str.startswith('under')&(y.odds<2.2)],s+' team-total Under odds<2.2')
y=tt[tt.sport=='football']; tri(y[(y.side=='over_h')],'football home team Over'); tri(y[(y.side=='over_a')],'football away team Over'); tri(y[y.side.str.startswith('over')&(y.favrel=='fav')],'football favourite team Over'); tri(y[y.side.str.startswith('over')&(y.favrel=='dog')],'football underdog team Over')
print('\n=== (f) basketball')
hc=x[B&(x.mid==223)]; to=x[B&(x.mid==225)]; ml=x[B&(x.mid==219)]
tri(hc[hc.hcp<0],'handicap: side giving points'); tri(hc[hc.hcp>0],'handicap: side receiving points')
tri(hc[(hc.hcp<0)&(hc.band=='b3')],'giving, near-even price 1.6-2.19'); tri(hc[(hc.hcp>0)&(hc.band=='b3')],'receiving, near-even price')
tri(hc[(hc.hcp<0)&(hc.side=='home')],'home giving'); tri(hc[(hc.hcp<0)&(hc.side=='away')],'away giving'); tri(hc[(hc.hcp>0)&(hc.side=='home')],'home receiving'); tri(hc[(hc.hcp>0)&(hc.side=='away')],'away receiving')
tri(ml[ml.favrel=='fav'],'moneyline favourite'); tri(ml[ml.favrel=='dog'],'moneyline underdog')
tri(to[to.side=='over'],'totals Over'); tri(to[to.side=='under'],'totals Under'); tri(to[(to.side=='over')&(to.band=='b3')],'totals Over near-even'); tri(to[(to.side=='under')&(to.band=='b3')],'totals Under near-even')
for g in ['NBA','NCAA','Europe','other','women']:
    print('  --',g); tri(hc[(hc.hcp<0)&(hc.bgroup==g)],g+' giving'); tri(hc[(hc.hcp>0)&(hc.bgroup==g)],g+' receiving'); tri(to[(to.side=='over')&(to.bgroup==g)],g+' Over'); tri(to[(to.side=='under')&(to.bgroup==g)],g+' Under'); tri(ml[(ml.favrel=='fav')&(ml.bgroup==g)],g+' ML favourite')
print('\n=== (g) ice hockey')
for m,nm in ((1,'regulation 1X2'),(406,'winner incl OT')):
    y=x[H&(x.mid==m)]; tri(y,nm+' all outcomes'); tri(y[y.favrel=='fav'],nm+' favourite'); tri(y[y.favrel=='dog'],nm+' underdog')
for m,nm in ((18,'total regulation'),(412,'total incl OT')):
    y=x[H&(x.mid==m)]; tri(y[y.side=='over'],nm+' Over'); tri(y[y.side=='under'],nm+' Under')
ah=x[H&(x.mid==16)]; tri(ah[ah.hcp==1.5],'AH +1.5 (either side)'); tri(ah[ah.hcp==-1.5],'AH -1.5 (either side)'); tri(ah[(ah.hcp==1.5)&(ah.side=='home')],'AH home +1.5'); tri(ah[(ah.hcp==1.5)&(ah.side=='away')],'AH away +1.5'); tri(ah[ah.hcp>0],'AH any + line'); tri(ah[ah.hcp<0],'AH any - line')
tri(x[H&(x.mid==10)],'double chance all')
print('\n=== (h) weekday v weekend')
ne=x[(x.fam!='exotic')&(x.odds<2.2)]
for s in ['football','basketball','ice hockey']:
    y=ne[ne.sport==s]; tri(y[y.wkend==1],s+' odds<2.2 weekend'); tri(y[y.wkend==0],s+' odds<2.2 weekday')
    for nm,m in (('train',1),('test',0)): diff(y[(y.wkend==1)&(y.train==m)],y[(y.wkend==0)&(y.train==m)],f'{s} weekend-weekday {nm}')
tri(fav[fav.wkend==1],'football 1X2 favourite weekend'); tri(fav[fav.wkend==0],'football 1X2 favourite weekday')
o15=x[F&(x.mid==18)&(x.side=='over')&(x.line.isin([1.5,2.5]))]; tri(o15[o15.wkend==1],'football Over 1.5/2.5 weekend'); tri(o15[o15.wkend==0],'football Over 1.5/2.5 weekday')
print('\n=== (i) women / youth+reserve v men first teams (non-exotic, odds<2.2)')
for s in ['football','basketball','ice hockey']:
    y=ne[ne.sport==s]
    for t in ['women','youth','amateur','top','cupintl','other']:
        z=y[y.tier==t]
        if z.ei.nunique()>=60: tri(z,f'{s} {t}')
    for nm,m in (('train',1),('test',0)):
        for t in ('women','youth'):
            a=y[(y.tier==t)&(y.train==m)]; b=y[y.tier.isin(['top','other'])&(y.train==m)]
            if a.ei.nunique()>=60: diff(a,b,f'{s} {t} minus men {nm}')
fw=r[(r.favrel=='fav')]; tri(fw[fw.tier=='women'],'football women 1X2 favourite'); tri(fw[fw.tier=='youth'],'football youth 1X2 favourite'); tri(fw[fw.tier.isin(['top','other'])],'football men 1X2 favourite')
