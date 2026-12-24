# Packs the settled tape into two fast tables for analysis (cache/panel/, gitignored):
#   outcomes.parquet  one row per settled outcome at the EARLIEST stored pre-match price (what TAPE.md reports on)
#   moves.parquet     main markets only: first and last stored price before kick-off, for price-movement studies
# Needs cache/tape_graded (TAPE_RESULTS=store python3 tape_grade.py all).  Usage: python3 build_panel_data.py
import json,gzip,glob,csv,os,datetime as dt
import pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'cache','panel'); os.makedirs(OUT,exist_ok=True)
MAIN={'1','10','11','16','18','29','219','223','225','406','410','186','251','256','258','19','20','68','60','166','139','900300','900301'}
def outcomes():
    cols={k:[] for k in('eid','sport','lg','fx','start','mid','mdesc','spec','desc','oid','odds','hp','ret','res','score','ht')}
    for f in sorted(glob.glob(os.path.join(HERE,'cache','tape_graded','*.jsonl.gz'))):
        with gzip.open(f,'rt') as g:
            for line in g:
                r=json.loads(line)
                for k in cols: cols[k].append(r.get(k))
    d=pd.DataFrame(cols)
    for k in('sport','lg','mid','mdesc','spec','desc','res','oid','fx','score','ht','eid'): d[k]=d[k].astype('category')
    d['odds']=d['odds'].astype('float32'); d['hp']=d['hp'].astype('float32'); d['ret']=d['ret'].astype('float32')
    d['day']=pd.to_datetime(d['start'],unit='ms').dt.strftime('%Y-%m-%d').astype('category')
    d.to_parquet(os.path.join(OUT,'outcomes.parquet'),index=False); return d
def moves(keys):
    """keys: set of (eid,mid,spec,oid) to follow -> first/last stored price at least 5 minutes before kick-off."""
    first={}; last={}
    for f in sorted(glob.glob(os.path.join(HERE,'..','papertrade','tape','*.csv.gz')),key=os.path.basename):
        b=os.path.basename(f)
        try: t=dt.datetime.strptime(b[:17],'%Y-%m-%d_%H%M%S').replace(tzinfo=dt.timezone.utc).timestamp()*1000
        except ValueError: t=dt.datetime.strptime(b[:10],'%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp()*1000+22*3600e3
        with gzip.open(f,'rt') as g:
            for r in csv.reader(g):
                if len(r)!=12 or r[5] not in MAIN: continue
                k=(r[0],r[5],r[7],r[9])
                if k not in keys: continue
                try: st=float(r[4]); v=(float(r[10]),float(r[11]),t)
                except ValueError: continue
                if t>st-300e3: continue
                if k not in first: first[k]=v
                last[k]=v
    rows=[(k[0],k[1],k[2],k[3],*first[k],*last[k]) for k in first]
    m=pd.DataFrame(rows,columns=['eid','mid','spec','oid','odds0','hp0','t0','odds1','hp1','t1'])
    m.to_parquet(os.path.join(OUT,'moves.parquet'),index=False); return m
if __name__=='__main__':
    d=outcomes(); print('outcomes',len(d),'fixtures',d['eid'].nunique(),'days',d['day'].nunique())
    x=d[d['mid'].isin(list(MAIN))]; keys=set(zip(x['eid'].astype(str),x['mid'].astype(str),x['spec'].astype(object).where(x['spec'].notna(),'').astype(str),x['oid'].astype(str)))
    m=moves(keys); print('moves',len(m),'with 2+ prices',int((m['t1']>m['t0']).sum()))
