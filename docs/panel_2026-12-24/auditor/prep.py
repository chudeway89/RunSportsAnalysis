# Build the leg table: every ledger leg joined to the unselected board (outcomes.parquet), plus control-cell stats.
import json,pandas as pd,numpy as np,re
G='/home/user/gsley/'
L=pd.DataFrame([json.loads(l) for l in open(G+'papertrade/legs.jsonl') if l.strip()])
L['eid']=L['key'].str.split('|').str[0]
B=pd.read_parquet(G+'engine/cache/panel/outcomes.parquet',columns=['eid','sport','mid','spec','oid','odds','hp','ret','res','day','desc','mdesc','score','start'])
for c in ['eid','mid','spec','oid','sport','res','day','desc','mdesc','score']: B[c]=B[c].astype(object)
B['spec']=B['spec'].fillna(''); B['mid']=B['mid'].astype(str)
B['key']=B['eid']+'|'+B['mid'].astype(str)+'|'+B['spec']+'|'+B['oid'].astype(str)
print('board dup keys',B['key'].duplicated().sum())
EDG=[1,1.1,1.2,1.3,1.4,1.5,1.6,1.8,2.0,2.2,2.6,3,4,6,10,1e9]
B['ob']=np.searchsorted(EDG,B['odds'].values,side='right')
B['w']=(B['res']=='W').astype(float); B['dec']=B['res'].isin(['W','L'])
B['e']=np.where(B['dec'],B['w']-B['hp'],np.nan)
cell=B.groupby(['sport','day','ob']).agg(c_n=('ret','size'),c_ret=('ret','mean'),c_e=('e','mean'),c_w=('w','mean'),c_hp=('hp','mean')).reset_index()
# coarser fallback: sport x ob over all days
M=L.merge(B[['key','sport','odds','hp','ret','res','day','desc','mdesc','score','ob','start']].rename(columns={'sport':'bsport','odds':'bodds','hp':'bhp','ret':'bret','res':'bres','score':'bscore'}),on='key',how='left')
M=M.merge(cell,left_on=['bsport','day','ob'],right_on=['sport','day','ob'],how='left',suffixes=('','_c'))
tk={}
for l in open(G+'papertrade/tickets.txt'):
    l=l.split('#')[0].strip()
    if l:
        p=l.split(); tk[p[0]]=(p[1] if len(p)>1 else '',' '.join(p[2:]))
T=pd.DataFrame([json.loads(l) for l in open(G+'papertrade/ticket_ledger.jsonl') if l.strip()])
M['label']=M['first_code'].map(lambda c:tk.get(c,('',''))[1])
M['owner']=M['label'].str.contains(r'user|trim|edit|rm-|from',case=False)
M=M.merge(T[['code','legs','status']].rename(columns={'code':'first_code','legs':'tlegs','status':'tstatus'}),on='first_code',how='left')
B['mon']=B['day'].str[:7]; B['mg']=B['odds']*B['hp']
c2=B.groupby(['sport','mid','day','ob']).agg(k_n=('ret','size'),k_ret=('ret','mean'),k_e=('e','mean'),k_mg=('mg','mean')).reset_index()
c3=B.groupby(['sport','mid','mon','ob']).agg(q_n=('ret','size'),q_ret=('ret','mean'),q_e=('e','mean'),q_mg=('mg','mean')).reset_index()
M['mon']=M['day'].str[:7]
M=M.merge(c2,left_on=['bsport','mid','day','ob'],right_on=['sport','mid','day','ob'],how='left',suffixes=('','_k'))
M=M.merge(c3,left_on=['bsport','mid','mon','ob'],right_on=['sport','mid','mon','ob'],how='left',suffixes=('','_q'))
thin=M['k_n']<30
for a in ('ret','e','mg'): M['m_'+a]=np.where(thin,M['q_'+a],M['k_'+a])
print('market-matched control: day cell used for',(~thin&M.bodds.notna()).sum(),'month cell for',(thin&M.bodds.notna()).sum())
M.to_pickle('legs_m.pkl'); T.to_pickle('tix.pkl'); cell.to_pickle('cell.pkl')
print(len(L),'legs; matched to board',M['bodds'].notna().sum())
print(pd.crosstab(M['res'].fillna('blank'),M['bres'].fillna('nomatch')))
print(B.loc[B['dec']==False,'ret'].describe()); print(B.groupby('res')['ret'].agg(['min','max','size']))
print(B[(B.res=='W')&(B.ret<B.odds-0.01)].shape, B[(B.res=='L')&(B.ret>0)].shape)
print(M['posted'].str[:7].value_counts().sort_index()); print(M.groupby(M['posted'].str[:7])['bodds'].apply(lambda s:s.notna().mean()))
print(M['owner'].value_counts(), M['tlegs'].isna().sum())
