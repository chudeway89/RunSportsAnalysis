# builds features.parquet from the tape. No returns are inspected here.
import pandas as pd, numpy as np, re
P='/home/user/gsley/engine/cache/panel/outcomes.parquet'
d=pd.read_parquet(P,columns=['eid','sport','lg','start','day','mid','spec','desc','odds','hp','ret','res','score'])
d['mid']=d.mid.astype(str).astype(int); d['sport']=d.sport.astype(str)
# ---- fixture table
f=d.drop_duplicates('eid')[['eid','sport','lg','start','day','score']].copy()
f['day']=f.day.astype(str); f['lg']=f.lg.astype(str)
ts=pd.to_datetime(f.start,unit='ms'); f['wkend']=(ts.dt.dayofweek>=5).astype(np.int8); f['dow']=ts.dt.dayofweek.astype(np.int8)
f['hour']=pd.cut(ts.dt.hour,[-1,11,16,20,23],labels=['h00_11','h12_16','h17_20','h21_23']).astype(str)
f['train']=(f.day<='2026-11-15').astype(np.int8)
l=f.lg.str.lower()
TOPF=['england / premier league','spain / laliga','italy / serie a','germany / bundesliga','france / ligue 1','netherlands / eredivisie',
 'portugal / liga portugal','international clubs / uefa champions league','international clubs / uefa europa league']
topb=['usa / nba','international / euroleague']; toph=['usa / nhl','russia / khl']
tier=np.where(l.str.contains(r'women|femenin|feminin|frauen|wnba|wcba|wkbl|wnbl|sdhl|pwhl|auroraliiga|\bw\b'),'women',
     np.where(l.str.contains(r'u1[5-9]|u2[0-3]|youth|reserve|juvenil|junior|primavera|\bmhl\b|ohl|whl|qmjhl|ncaa|university'),'youth',
     np.where(l.str.contains(r'amateur|friendl'),'amateur',
     np.where(((f.sport=='football')&l.isin(TOPF))|((f.sport=='basketball')&l.isin(topb))|((f.sport=='ice hockey')&l.isin(toph)),'top',
     np.where(l.str.contains(r'^international|cup|copa|coupe|pokal|kupa|taca|coppa|beker'),'cupintl','other')))))
f['tier']=tier
f['country']=f.lg.str.split(' / ').str[0]
bg=np.where(l=='usa / nba','NBA',np.where(l.str.startswith('usa / ncaa'),'NCAA',np.where(l.str.contains('women|wcba|wkbl|wnbl'),'women',
   np.where(f.country.isin(['International','Spain','Italy','France','Germany','Greece','Turkiye','Serbia','Lithuania','Poland','Czechia','Israel','Finland','Sweden','Iceland','Austria','Romania','Bulgaria','England','Portugal','Slovenia','Hungary','Belgium','Slovakia','Cyprus','Switzerland','Estonia','Denmark','Norway','Croatia','Ukraine','Russia','Netherlands','Latvia']),'Europe','other'))))
f['bgroup']=np.where(f.sport=='basketball',bg,'')
# league avg goals so far (football, strictly earlier days)
sc=f.score.astype(str).str.extract(r'^(\d+):(\d+)$').astype(float); f['tg']=sc[0]+sc[1]
ff=f[f.sport=='football'].groupby(['lg','day']).tg.agg(['sum','count']).reset_index().sort_values(['lg','day'])
ff['cs']=ff.groupby('lg')['sum'].cumsum()-ff['sum']; ff['cn']=ff.groupby('lg')['count'].cumsum()-ff['count']
ff['lgavg']=np.where(ff.cn>=10,ff.cs/ff.cn.clip(lower=1),np.nan)
f=f.merge(ff[['lg','day','lgavg']],on=['lg','day'],how='left')
f['lgg']=np.where(f.lgavg.isna(),'unk',np.where(f.lgavg<2.5,'lo',np.where(f.lgavg<=2.9,'mid','hi')))
# favourite from main market
mm=d[((d.sport=='football')&(d.mid==1))|((d.sport=='ice hockey')&(d.mid==1))|((d.mid.isin([219,406,251,340,186]))&~d.sport.isin(['football']))]
mm=mm[mm.desc.astype(str).isin(['Home','Away'])]
# prefer mid 1 for hockey, else 406
mm=mm.sort_values('mid').drop_duplicates(['eid','desc'])
pv=mm.pivot(index='eid',columns='desc',values='hp').rename(columns={'Home':'pH','Away':'pA'}).reset_index()
f=f.merge(pv,on='eid',how='left')
mx=f[['pH','pA']].max(axis=1)
f['favtype']=np.where(f.pH.isna()|f.pA.isna(),'na',np.where(f.pH>=f.pA,np.where(mx>=0.55,'HF_strong','HF_mild'),np.where(mx>=0.55,'AF_strong','AF_mild')))
f['favside']=np.where(f.favtype=='na','',np.where(f.pH>=f.pA,'h','a'))
# ---- outcome features
FAM_F={1:'result',10:'dc',11:'dnb',12:'dnb',13:'dnb',16:'ah',14:'ehcp',18:'totals',19:'teamtot',20:'teamtot',29:'btts',166:'corners',900300:'corners',900301:'corners',139:'cards'}
H1=[60,63,64,65,66,68,69,70,71,74,75,76,77,78,79,81,810001,810002,900036,900037,900031,900032,552]
H2=[83,85,86,87,88,90,91,92,93,94,95,96,97,98,900029,900030,900038,900052,553]
TW=[26,27,28,31,32,33,34,56,57,58,59,854,858,60000]
for m in H1: FAM_F[m]='h1'
for m in H2: FAM_F[m]='h2'
for m in TW: FAM_F[m]='twoway'
FAM_H={1:'result',10:'dc',406:'ml_ot',14:'ehcp',16:'ah',18:'totals',412:'totals_ot',19:'teamtot',20:'teamtot',29:'btts',410:'ah_ot'}
FAM_B={219:'ml',223:'hcp',225:'totals',227:'teamtot',228:'teamtot'}
fam=np.full(len(d),'exotic',dtype=object); s=d.sport.values; m=d.mid.values
isf=s=='football'; ish=s=='ice hockey'
fam[isf]=pd.Series(m[isf]).map(FAM_F).fillna('exotic').values
fam[ish]=pd.Series(m[ish]).map(FAM_H).fillna('exotic').values
o=~(isf|ish); fam[o]=pd.Series(m[o]).map({**FAM_B,251:'ml',340:'ml',186:'ml',238:'totals'}).fillna('exotic').values
d['fam']=fam
ds=d.desc.astype(str)
side=np.where(ds.str.startswith('Over'),'over',np.where(ds.str.startswith('Under'),'under',np.where(ds=='Yes','yes',np.where(ds=='No','no',
 np.where(ds=='Home or Draw','1X',np.where(ds=='Draw or Away','X2',np.where(ds=='Home or Away','12',
 np.where(ds.str.match(r'^Home(\s\(|$)'),'home',np.where(ds.str.match(r'^Away(\s\(|$)'),'away',np.where(ds.str.match(r'^Draw(\s\(|$)'),'draw',
 np.where(ds.isin(['Odd','Even']),ds.str.lower(),'other')))))))))))
# team carried by market
TH={19,227,69,91,23,450002,450005,31,33,56,76,96,27,900300,900036,900038,900029,900032,854}
TA={20,228,70,92,24,450003,450006,32,34,57,77,97,28,900301,900037,900052,900030,900031,858}
team=np.where(d.mid.isin(TH),'h',np.where(d.mid.isin(TA),'a',''))
d['side']=np.where(team!='',pd.Series(side)+'_'+team,side)
# handicap sign for AH/hcp
hc=ds.str.extract(r'\(([+-]?\d+\.?\d*)\)$')[0].astype(float)
d['hcp']=hc.astype('float32')
d['line']=d.spec.astype(str).str.extract(r'total=(\d+\.?\d*)')[0].astype('float32')
od=d.odds.values
d['band']=np.where(od<1.3,'b1',np.where(od<1.6,'b2',np.where(od<2.2,'b3',np.where(od<4,'b4','b5'))))
d=d.merge(f[['eid','train','wkend','hour','tier','country','bgroup','lgg','favtype','favside','day','lg','pH','pA']].rename(columns={'day':'day2','lg':'lg2'}),on='eid',how='left')
tm=np.where(team!='',team,np.where(np.isin(side,['home']),'h',np.where(np.isin(side,['away']),'a','')))
d['favrel']=np.where((tm=='')|(d.favside==''),'na',np.where(tm==d.favside,'fav','dog'))
d['win']=(d.res=='W').astype(np.int8); d['void']=(d.res=='V').astype(np.int8)
d['ei']=pd.factorize(d.eid)[0].astype(np.int32); d['di']=pd.factorize(d.day2)[0].astype(np.int16)
keep=['ei','di','sport','mid','fam','side','hcp','line','band','train','wkend','hour','tier','country','bgroup','lgg','favtype','favrel','odds','hp','ret','win','void','lg2','day2','pH','pA']
x=d[keep].copy()
for c in ['sport','fam','side','band','hour','tier','country','bgroup','lgg','favtype','favrel','lg2','day2']: x[c]=x[c].astype('category')
x.to_parquet('features.parquet')
print(x.shape); print(pd.crosstab(x.sport,x.fam).T.to_string()); print(x.side.value_counts().to_string()); print(f.groupby(['sport','tier']).size().unstack().to_string())
print(f.lgg.value_counts(), f.favtype.value_counts(), f.groupby('train').size())
