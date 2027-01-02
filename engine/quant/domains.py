# THE MARKETS THE AGENT KNOWS. Each domain says how to recognise a task, how to turn it into the four numbers of
# core.py (b, cost, base, p), which rules apply and how large a position may be.
# The limits are starting values taken from the statistics guides and this repository's own rules (CLAUDE.md section 5);
# they are caps, not targets.
import re
from . import core

CCY='EUR|USD|GBP|JPY|CHF|AUD|NZD|CAD|NGN|ZAR|CNY|CNH|SEK|NOK|MXN|TRY|SGD|HKD'
COMMON_RULES=[
    'Say the market probability and your own, with a named reason. No number or no reason means no trade yet.',
    'Start from the base rate (the market probability) and move it only for a named piece of evidence.',
    'Take a position only when the edge is larger than every cost plus your own error.',
    'Judge a record by the average of (result minus price paid), never by the win rate.',
    'Count every idea tested and raise the bar on t to match; a result is proven at t of 3 or more, holding in the later half.',
    'Positions that win and lose together are one position: add them up before sizing.',
    'Size at a quarter to a half of Kelly, then apply the caps, and take the smaller number.',
    'Weak evidence means small size. Move up one evidence level before adding money.',
    'Separate what you have checked yourself from what you assume, and test the belief the plan depends on most cheaply first.',
]

def _num(t,*names,default=None):
    for n in names:
        if t.get(n) is not None: return float(t[n])
    return default

# ---- framing: task -> dict(b, cost, base, margin, price, notes[]) ----------------------------------------------------
def frame_sports(t):
    notes=[]
    legs=t.get('legs')
    if legs:                                           # an accumulator is ONE bet at its joint probability
        odds=1.0; base=1.0; p=1.0 if all(l.get('p') is not None for l in legs) else None
        for l in legs:
            odds*=float(l['odds']); base*=float(l.get('house_p') or 1.0/float(l['odds'])/1.06)
            if p is not None: p*=float(l['p'])
        if p is not None and t.get('p') is None: t['p']=p
        notes.append(f'{len(legs)} legs treated as one bet at the joint probability; the margin is paid on every leg.')
        if len(legs)>6: notes.append('More than 6 legs: on this repository\'s record tickets of 13+ legs returned -96%.')
    else:
        odds=_num(t,'odds'); base=_num(t,'house_p','market_p')
        if base is None and t.get('book'):             # all outcome odds of the market -> remove the overround
            prices=[1.0/float(o) for o in t['book']]; base=core.devig(prices)[int(t.get('book_index',0))]
            notes.append(f'Overround {100*core.overround(prices):.1f}% removed from the book.')
        if base is None:
            base=1.0/odds/1.06; notes.append('No house probability given: a 6% margin was ASSUMED.')
    return dict(b=odds-1.0,cost=0.0,base=base,price=1.0/odds,margin=1.0/odds-base,notes=notes)
def frame_prediction(t):
    notes=[]
    ask=_num(t,'ask','yes_ask','price'); bid=_num(t,'bid','yes_bid'); fee=_num(t,'fee',default=0.0)
    if ask>1: ask/=100.0                               # prices given in cents
    if bid is not None and bid>1: bid/=100.0
    if str(t.get('side','yes')).lower()=='no':         # buying NO costs 1 - YES bid: same maths on the other side
        ask,bid=(1.0-bid if bid is not None else 1.0-ask),(1.0-ask)
        notes.append('Buying NO: prices converted to the NO side; p must be your probability of NO.')
    base=(ask+bid)/2.0 if bid is not None else ask
    if t.get('outcome_asks'):
        pr=[a/100.0 if a>1 else a for a in map(float,t['outcome_asks'])]; base=core.devig(pr)[int(t.get('outcome_index',0))]
        notes.append(f'Overround {100*core.overround(pr):.1f}% removed across the outcomes.')
        if core.overround(pr)<0: notes.append('Asks add up to less than 1: check fees and depth before calling it arbitrage.')
    elif bid is None: notes.append('No bid given: the ask was used as the market probability, which overstates it.')
    c=ask+fee
    days=_num(t,'days_to_resolve')
    if days and t.get('p') is not None: notes.append(f'Annualised return if right: {100*core.annualized(float(t["p"]),c,days):.0f}% ({days:g} days to resolve).')
    return dict(b=(1.0-c)/c,cost=0.0,base=base,price=c,margin=c-base,notes=notes)
def frame_trade(t):
    notes=[]
    entry=_num(t,'entry'); stop=_num(t,'stop'); target=_num(t,'target')
    risk=abs(entry-stop); reward=abs(target-entry)
    costs=_num(t,'spread',default=0.0)+_num(t,'commission',default=0.0)+_num(t,'slippage',default=0.0)+_num(t,'financing',default=0.0)
    if costs==0: notes.append('No costs given: spread, commission, slippage and financing were ASSUMED to be zero.')
    base=core.random_walk_base(risk,reward)
    notes.append(f'Base rate {100*base:.1f}%: a price with no drift reaches this target before this stop that often.')
    if t.get('leverage') and float(t['leverage'])>10: notes.append('Leverage above 10: size from the stop distance, not from the margin available.')
    return dict(b=reward/risk,cost=costs/risk,base=base,price=core.breakeven(reward/risk,costs/risk),margin=core.breakeven(reward/risk,costs/risk)-base,notes=notes)

TRADE_NEEDS=['entry','stop','target','spread or commission (costs)','p (your chance of reaching the target first)','why']
DOMAINS={
 'sports_betting':dict(label='Sports betting (fixed odds)',frame=frame_sports,error=0.05,record_sd=0.45,
    keys=('odds','legs','house_p','book','booking_code'),
    words={'sportybet':5,'booking code':5,'accumulator':4,'acca':4,'odds':2,'over 2.5':4,'1x2':4,'handicap':2,'fixture':3,'kick-off':3,
           'bookmaker':3,'bet slip':3,'parlay':4,'moneyline':4,'league':2,'draw no bet':4,'both teams':3,' v ':1,' vs ':1},
    needs=['odds','house_p or book (all outcome odds)','p (your probability)','why'],
    caps=dict(position=0.02,lead=0.005,theme=0.15,total=0.15,daily_loss=0.15,kelly=0.25),divergence_skip=0.15,
    rules=['Remove the overround before comparing a price with your probability; the margin is the cost of the bet.',
           'Choose on cost: the cheapest instrument for the same bet, top leagues, legs at 1.30-3.00, stated margin at most 9%.',
           'An accumulator is one bet at its joint probability; every extra leg multiplies the margin and the variance.',
           'If your probability is more than 15 points above the house, skip the leg: that is an error, not value.',
           'Research is a veto (named absences, rotation, venue conflicts), not a probability generator.',
           'Record the price before kick-off and the closing price; never grade on a price seen after the result.']),
 'prediction_market':dict(label='Prediction market (binary contracts)',frame=frame_prediction,error=0.05,record_sd=0.45,
    keys=('ask','bid','yes_ask','yes_bid','outcome_asks','days_to_resolve'),
    words={'polymarket':6,'kalshi':6,'prediction market':6,'contract':2,'resolves':4,'resolution':3,'yes share':4,'no share':4,
           'cents':2,'election':2,'up/down':3,'strike':1,'oracle':3},
    needs=['ask (and bid)','fee','p (your probability)','why','days_to_resolve'],
    caps=dict(position=0.05,lead=0.005,theme=0.15,total=0.40,daily_loss=0.03,kelly=0.25),divergence_skip=None,
    rules=['Use the ask when buying and the bid when selling; the mid can be far from any price you can trade at.',
           'Make the outcome prices add up to 100% before comparing them with your model.',
           'The edge must exceed the fee plus half the spread plus your model error.',
           'Rank candidates by annualised return: the same edge paid in a month beats it paid in a year.',
           'Model the exact source that resolves the market; near the strike with little time left, noise decides.',
           'Buying favourites at 95 cents gives many small wins and one large loss: check the average after costs, not the win rate.']),
 'equities':dict(label='Shares',frame=frame_trade,error=0.05,record_sd=1.0,
    keys=('ticker','shares'),
    words={'stock':4,'stocks':4,'shares':4,'equity':2,'equities':4,'earnings':3,'nyse':5,'nasdaq':5,'dividend':4,'ticker':4,'etf':4,
           's&p':4,'ngx':4,'ipo':3},
    needs=TRADE_NEEDS,
    caps=dict(position=0.01,lead=0.0025,theme=0.03,total=0.06,daily_loss=0.03,kelly=0.25),divergence_skip=None,
    rules=['The base rate is a price with no drift: reward-to-risk of 2 means about 1 chance in 3 before costs.',
           'Count commission, spread, slippage and borrowing in the break-even before looking for an edge.',
           'A stop is not a guarantee: prices gap overnight and on earnings, so the loss can exceed the stop.',
           'Positions in one sector or on one theme are one position; cap them together.',
           'A backtest is evidence only out of sample, with no data from the future, and after counting every variant tried.',
           'A yearly Sharpe ratio of 0.5 takes 16 years to reach t of 2: a small edge is almost impossible to prove, so size small.']),
 'forex':dict(label='Currencies',frame=frame_trade,error=0.05,record_sd=1.0,
    keys=('pair','pips','lots'),
    words={'forex':6,'fx':3,'pips':5,'pip':4,'lot':2,'lots':3,'currency pair':5,'leverage':2,'swap':2,'central bank':2,'carry':2},
    needs=TRADE_NEEDS+['pair'],
    caps=dict(position=0.01,lead=0.0025,theme=0.03,total=0.06,daily_loss=0.03,kelly=0.25),divergence_skip=None,
    rules=['The base rate is a price with no drift: reward-to-risk of 2 means about 1 chance in 3 before costs.',
           'The spread is paid on every trade and widens around news and the daily rollover; overnight financing is a cost too.',
           'Size from the stop distance and the risk per trade, never from the leverage the broker offers.',
           'Pairs that share a currency move together: two dollar pairs are one position.',
           'The market closes at the weekend and can reopen through a stop.',
           'A backtest is evidence only out of sample, with no data from the future, and after counting every variant tried.']),
 'crypto':dict(label='Crypto assets',frame=frame_trade,error=0.08,record_sd=1.0,
    keys=('coin','token'),
    words={'crypto':6,'bitcoin':4,'btc':3,'ethereum':4,'eth':2,'altcoin':5,'token':2,'funding rate':4,'stablecoin':4,'binance':3},
    needs=TRADE_NEEDS,
    caps=dict(position=0.01,lead=0.0025,theme=0.03,total=0.06,daily_loss=0.03,kelly=0.25),divergence_skip=None,
    rules=['The base rate is a price with no drift: reward-to-risk of 2 means about 1 chance in 3 before costs.',
           'Returns have fat tails and jumps: a normal curve is too confident, so the model error here is set wider.',
           'Count exchange fees, spread and funding; the market never closes, so a stop can be hit at any hour.',
           'Most coins move with bitcoin: treat them as one position.',
           'Money held on an exchange carries the risk of that exchange; cap it per venue.',
           'A backtest is evidence only out of sample, with no data from the future, and after counting every variant tried.']),
}
PAIR=re.compile(rf'\b({CCY})\s?/?\s?({CCY})\b')

def identify(task):
    """-> dict(domain, confidence 0-1, scores, reasons, alternatives). task is a dict of fields or free text.
    An explicit task['domain'] wins. A close second is reported so the caller can ask which market is meant."""
    if isinstance(task,dict) and task.get('domain') in DOMAINS:
        return dict(domain=task['domain'],confidence=1.0,scores={task['domain']:99},reasons=['domain given'],alternatives=[])
    text=(task if isinstance(task,str) else ' '.join(f'{k} {v}' for k,v in task.items() if isinstance(v,(str,int,float)))).lower()
    keys=set(task) if isinstance(task,dict) else set()
    scores={d:0.0 for d in DOMAINS}; why={d:[] for d in DOMAINS}
    for d,D in DOMAINS.items():
        for k in D['keys']:
            if k in keys: scores[d]+=4; why[d].append(f'field "{k}"')
        for w,s in D['words'].items():
            if w in text: scores[d]+=s; why[d].append(f'"{w.strip()}"')
    m=PAIR.search(text.upper())
    if m and m.group(1)!=m.group(2): scores['forex']+=5; why['forex'].append(f'currency pair {m.group(1)}/{m.group(2)}')
    if re.search(r'\$[A-Z]{1,5}\b',task if isinstance(task,str) else ''): scores['equities']+=3; why['equities'].append('ticker symbol')
    if keys&{'entry','stop','target'} and not any(scores[d] for d in ('equities','forex','crypto')):
        scores['equities']+=1; why['equities'].append('entry/stop/target with no market named')
    rank=sorted(scores.items(),key=lambda kv:-kv[1]); (top,s1),(second,s2)=rank[0],rank[1]
    if s1==0: return dict(domain=None,confidence=0.0,scores=scores,reasons=['nothing in the task names a market'],alternatives=list(DOMAINS))
    return dict(domain=top,confidence=round(s1/(s1+s2),2),scores=scores,reasons=why[top],alternatives=[second] if s2>=0.6*s1 else [])
