from lib import *
x=load(['ei','sport','fam','side','band','train','wkend','hour','tier','lgg','favtype','line','odds','hp','ret','win','void'])
x['line']=x.line.fillna(-1)
SC={'S1':['sport','fam','side','band'],'S2':['sport','fam','side','band','tier'],'S3':['sport','fam','side','wkend'],
    'S4':['sport','fam','side','favtype'],'S6':['sport','fam','side','hour']}
res=[]
for nm,k in SC.items():
    t=cl(x,k+['train']); t['slice']=nm+':'+t[k].astype(str).agg('|'.join,axis=1); res.append(t[['slice','train','n','G','roi','se','t','d','dse','dt']])
y=x[(x.sport=='football')&x.fam.isin(['totals','teamtot'])]
k=['fam','side','line','lgg']; t=cl(y,k+['train']); t['slice']='S5:'+t[k].astype(str).agg('|'.join,axis=1); res.append(t[['slice','train','n','G','roi','se','t','d','dse','dt']])
r=pd.concat(res); a=r[r.train==1].merge(r[r.train==0],on='slice',suffixes=('_tr','_te'))
a=a[(a.G_tr>=150)&(a.G_te>=150)].copy(); a.to_csv(D+'scan_all.csv',index=False)
print('slices tested (>=150 fixtures each period):',len(a), 'by scheme:',a.slice.str[:2].value_counts().to_dict())
print('train ROI>0:',(a.roi_tr>0).sum(),' test ROI>0:',(a.roi_te>0).sum(), ' both>0:',((a.roi_tr>0)&(a.roi_te>0)).sum())
def wc(u,v,w): 
    mu,mv=np.average(u,weights=w),np.average(v,weights=w); return np.average((u-mu)*(v-mv),weights=w)/np.sqrt(np.average((u-mu)**2,weights=w)*np.average((v-mv)**2,weights=w))
w=1/(a.dse_tr**2+a.dse_te**2); print('weighted corr train v test of (win-hp):',round(wc(a.d_tr,a.d_te,w),3),' of ROI:',round(wc(a.roi_tr,a.roi_te,1/(a.se_tr**2+a.se_te**2)),3))
for sch in ['S1','S2','S3','S4','S5','S6']:
    b=a[a.slice.str.startswith(sch)]; w=1/(b.dse_tr**2+b.dse_te**2); print('  ',sch,len(b),'corr(win-hp)',round(wc(b.d_tr,b.d_te,w),3))
c=a[(a.roi_tr>0)&(a.t_tr>=1.0)].copy()
c['p']=1-stats.norm.cdf(c.t_te); c=c.sort_values('p'); m=len(c)
c['bh']=c.p<=0.10*np.arange(1,m+1)/m; kbh=(np.where(c.bh)[0].max()+1) if c.bh.any() else 0
print(f"\ntrain-profitable (ROI>0, t>=1): {m}.  expected by chance if all slices were at their true negative margin: far fewer than {len(a)}*0.16={len(a)*0.16:.0f}")
print('of those: test ROI>0:',(c.roi_te>0).sum(),' test one-sided p<0.05:',(c.p<0.05).sum(),' BH(10%) survivors:',kbh,' Bonferroni(5%) survivors:',(c.p<0.05/m).sum())
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',70); pd.set_option('display.max_rows',200)
f=lambda v:round(v*100,1)
o=c.assign(roi_tr=f(c.roi_tr),se_tr=f(c.se_tr),roi_te=f(c.roi_te),se_te=f(c.se_te),d_tr=f(c.d_tr),d_te=f(c.d_te),p=c.p.round(4))[['slice','n_tr','G_tr','roi_tr','se_tr','d_tr','n_te','G_te','roi_te','se_te','d_te','p']]
print(o.to_string(index=False)); o.to_csv(D+'scan_trainprofitable.csv',index=False)
# pooled portfolio: every outcome in a train-profitable slice (per scheme, so nothing is double counted)
for sch,k in SC.items():
    cc=c[c.slice.str.startswith(sch)]
    if not len(cc): print(sch,'no train-profitable slices'); continue
    kk=cc.slice.str[3:].str.split('|',expand=True); kk.columns=k
    xx=x[k].astype(str); m=xx.merge(kk.assign(_h=1),on=k,how='left')._h.notna().values; y=x[m]
    for nm,mk in (('train',1),('test',0)):
        q=one(y[y.train==mk]); print(f"pooled {sch} ({len(cc)} slices) {nm}: n={int(q.n)} fx={int(q.G)} ROI={q.roi*100:+.1f}% ±{196*q.se:.1f}  win-hp={q.d*100:+.2f}pp ±{196*q.dse:.2f}")
# looser screen: every slice with train ROI>0 (no t bar)
c2=a[a.roi_tr>0]; print(f"\nlooser screen, train ROI>0: {len(c2)} slices; test ROI>0 in {(c2.roi_te>0).sum()} ; n-weighted mean test ROI {np.average(c2.roi_te,weights=c2.n_te)*100:+.1f}% ; all-slice n-weighted test ROI {np.average(a.roi_te,weights=a.n_te)*100:+.1f}%")
# persistent calibration error (win-hp), both periods |t|>=2 same sign
pz=a[(np.sign(a.dt_tr)==np.sign(a.dt_te))&(a.dt_tr.abs()>=2)&(a.dt_te.abs()>=2)]
print(f"slices where hp is off in the same direction in both periods (|t|>=2 each): {len(pz)} of {len(a)} (chance alone ~{len(a)*0.05*0.05/2:.0f})")
print(pz.assign(d_tr=f(pz.d_tr),d_te=f(pz.d_te),roi_tr=f(pz.roi_tr),roi_te=f(pz.roi_te))[['slice','G_tr','d_tr','dt_tr','G_te','d_te','dt_te','roi_tr','roi_te']].round(1).sort_values('d_te').to_string(index=False))
