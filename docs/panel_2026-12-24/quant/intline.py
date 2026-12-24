# intline.py: integer (push) lines v half lines: does hp treat the push correctly, and what is the realised return?
import pandas as pd, numpy as np
pd.set_option('display.width',260,'display.max_rows',400)
R=pd.read_parquet('rows.parquet'); R['y']=(R.res=='W').astype(float); R['dec']=R.res.isin(['W','L']); R['push']=(R.res=='V').astype(float)
def clus(x,g):
    x=np.asarray(x,float); n=len(x); m=x.mean(); s=pd.Series(x-m).groupby(np.asarray(g)).sum(); return m,np.sqrt((s**2).sum())/n
def tab(sub,keys):
    rows=[]
    for k,g in sub.groupby(keys):
        dd=g[g.dec]; m,s=clus(g.ret-1,g.eid); e,se=clus(dd.y-dd.hp,dd.eid); e2,se2=clus(dd.y-dd.pm,dd.eid)
        rows.append(dict(key=k,n=len(g),fix=g.eid.nunique(),odds=g.odds.mean(),hp=g.hp.mean(),pm=g.pm.mean(),push_real=g.push.mean(),push_model=g.pp.mean(),
          win_cond=dd.y.mean(),win_minus_hp=e,se=se,t=e/se,win_minus_pm=e2,stated_margin=1-(g.odds*g.hp).mean(),ret=m,ret_se=s))
    return pd.DataFrame(rows).set_index('key').round(4)
for fam in ['O/U integer line','O/U half line','Asian hcp whole line','Asian hcp half line','1H O/U integer line','1H Asian hcp whole line','Draw no bet','Home no bet','Away no bet','1H Draw no bet','Both halves under 1.5','Win-or-Over combo']:
    s=R[R.fam==fam]; print('\n==',fam); print(tab(s,['spec','desc']).sort_values('n',ascending=False).head(12).to_string())
# same fixtures: Under 3 (push) v Under 2.5 and Under 3.5 ; test split
s=R[(R.fam=='O/U integer line')]
for nm,sub in (('train',s[s.train]),('test',s[~s.train])):
    print('\nO/U integer',nm); print(tab(sub,['spec','desc']).to_string())
# Is integer-line hp = pw/(1-pp) of the house's own half lines?  use house half-line hp on the same fixture
d=pd.read_parquet('fb.parquet',columns=['eid','mid','spec','desc','hp','odds','ret','res'])
o=d[(d.mid=='18')&d.desc.str.startswith('Under')].pivot_table(index='eid',columns='spec',values='hp',aggfunc='first')
for a,b,c in (('total=2.5','total=3','total=3.5'),('total=1.5','total=2','total=2.5')):
    x=o[[a,b,c]].dropna(); cond=x[a]/(1-(x[c]-x[a]))
    print(f'{b}: n={len(x)} house hp(Under) {x[b].mean():.4f} | implied by its own half lines, push excluded {cond.mean():.4f} | push counted half {(x[a]+(x[c]-x[a])/2).mean():.4f} | corr(hp,cond) {np.corrcoef(x[b],cond)[0,1]:.4f} sd diff {(x[b]-cond).std():.4f}')
