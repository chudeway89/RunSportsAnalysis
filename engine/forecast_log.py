# Log our own probability for every leg BEFORE kick-off, so scorecard.py can grade us against the house.
#   from forecast_log import log;  log(legs, code, date)
# Each leg needs eid, mid, spec, oid and 'mp' (our probability); 'hp' (house) and 'why' (one-line reason) are kept when present.
# A leg is written once: the first forecast for a key stands, later ones are ignored (no editing after the fact).
import json,os,time
PATH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','papertrade','forecasts.jsonl')
def key(l): return f"{l['eid']}|{l['mid']}|{l.get('spec') or ''}|{l['oid']}"
def log(legs,code,date,path=PATH):
    seen=set()
    try:
        for line in open(path):
            try: seen.add(json.loads(line)['key'])
            except Exception: pass
    except FileNotFoundError: pass
    n=0
    with open(path,'a') as f:
        for l in legs:
            k=key(l)
            if l.get('mp') is None or k in seen: continue
            if l.get('ko') and l['ko']<time.time()*1000: continue          # never log a forecast for a game that has started
            seen.add(k); n+=1
            f.write(json.dumps(dict(key=k,code=code,date=date,p=round(float(l['mp']),4),hp=l.get('hp') or l.get('p'),odds=l.get('odds'),why=l.get('why','')))+'\n')
    return n
