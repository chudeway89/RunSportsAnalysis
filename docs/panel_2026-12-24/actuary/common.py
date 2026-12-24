import pandas as pd, numpy as np, re
P='/home/user/gsley/engine/cache/panel/outcomes.parquet'
BANDS=[1.0,1.30,1.60,2.20,4.0,10.0,1e9]
BL=['<1.30','1.30-1.59','1.60-2.19','2.20-3.99','4.00-9.99','10+']
def load(cols):
    d=pd.read_parquet(P,columns=cols)
    for c in d.columns:
        if str(d[c].dtype)=='category' and c in('mid','day'): d[c]=d[c].astype(str)
    if 'odds' in d: d['band']=pd.cut(d.odds,BANDS,labels=BL,right=False)
    return d
def cl(x,g):
    """clustered mean, se, n, clusters"""
    x=np.asarray(x,float); g=pd.factorize(np.asarray(g))[0]
    N=len(x); 
    if N==0: return (np.nan,np.nan,0,0)
    G=g.max()+1; s=np.bincount(g,x,G); n=np.bincount(g,minlength=G)
    m=s.sum()/N
    se=np.sqrt(((s-m*n)**2).sum()*G/max(G-1,1))/N if G>1 else np.nan
    return (m,se,N,G)
TOP=r'^(England / Premier League|Spain / LaLiga|Italy / Serie A|Germany / Bundesliga|France / Ligue 1|International Clubs / UEFA (Champions|Europa|Conference) League)$'
SEC=r'^(England / (Championship|League One|League Two)|Spain / LaLiga 2|Italy / Serie B|Germany / 2\. Bundesliga|France / Ligue 2|Netherlands / Eredivisie|Portugal / (Primeira Liga|Liga Portugal)|Belgium / (Pro League|First Division A)|Turkiye / Super Lig|Scotland / Premiership|Brazil / Brasileiro Serie A|Argentina / Primera LPF|USA / MLS|Mexico / Liga MX|Japan / J1 League|Austria / Bundesliga|Switzerland / Super League|Denmark / Superliga|Sweden / Allsvenskan|Norway / Eliteserien|Poland / Ekstraklasa|Greece / Super League|Czechia / (1\. Liga|Chance Liga)|Saudi Arabia / (Saudi )?Pro(fessional)? League|International / .*)$'
JUNK=r'(?:Amateur|U1[0-9]|U2[0-9]|Women|Youth|Reserve|Friendl)'
def tier(lgs):
    u=pd.Series(pd.unique(lgs)); t=pd.Series('3 minor',index=u.values)
    t[u[u.str.match(SEC)].values]='2 second'
    t[u[u.str.contains(JUNK,regex=True)].values]='4 amateur/youth/women/friendly'
    t[u[u.str.match(TOP)].values]='1 top'
    return t
