# THE DECISION AGENT: works out which market a task belongs to, applies that market's rules, and walks the same five
# steps every time:  Price -> Probability -> Edge -> Evidence -> Size.  No network, no LLM; the research that produces
# a probability happens outside and arrives here as `p` and `why`.
#
#   cd engine && python3 -m quant.agent '{"odds":1.39,"house_p":0.696,"p":0.72,"why":"both sides score freely"}'
#   cd engine && python3 -m quant.agent "long EUR/USD, 40 pip stop"          (free text: names the market and what is missing)
#
# Task fields (all optional except what the market needs; `python3 -m quant.agent --help` lists them per market):
#   domain        force a market: sports_betting, prediction_market, equities, forex, crypto
#   p, why        our probability that the position wins, and the named reason for it
#   error         how wrong p can be (default 5 points; 8 for crypto)
#   record        our past trades of this kind: [{"y":1,"price":0.71,"day":"2026-12-01","close":0.73}, ...]
#                 or [{"r":-1.0,"day":...}, ...] in returns per 1 at risk.  No record = no proof = no real stake.
#   ideas_tested  how many rules/variants were tried to find this one (raises the bar on t)
#   theme_open    share of the bankroll already at risk on the same theme (same day's slate, same event, same currency)
#   beliefs       [{"text":"...","checked":true|false}]: what the plan rests on; unchecked ones are assumptions
# Output: a dict (and a printed report) with the verdict SKIP / NO TRADE YET / PAPER TRADE / SMALL / TRADE and the reasons.
import json,math,sys
from . import core
from .domains import DOMAINS,COMMON_RULES,identify

def _record(rec,bar,sd_default):
    """Grade a record of past trades: n, profit per 1 staked, mean of (result - price), t (clustered by day), level."""
    if not rec: return dict(n=0,level=0)
    rec=sorted(rec,key=lambda r:str(r.get('day','')))
    if 'r' in rec[0]: xs=[float(r['r']) for r in rec]; profit=sum(xs)/len(xs)
    else:
        xs=[float(r['y'])-float(r['price']) for r in rec]
        profit=sum(float(r['y'])/float(r['price'])-1.0 for r in rec)/len(rec)
    days=[r.get('day') for r in rec]
    T=core.tstat(xs,days if all(days) else None)
    later=xs[len(xs)//2:]; clv=[float(r['close'])-float(r['price']) for r in rec if r.get('close') is not None and 'price' in r]
    clv_mean=sum(clv)/len(clv) if len(clv)>=20 else None
    sd=math.sqrt(sum((x-T['mean'])**2 for x in xs)/len(xs)) or sd_default
    return dict(n=len(xs),groups=T['groups'],profit=profit,mean=T['mean'],t=T['t'],later=sum(later)/len(later),clv=clv_mean,
                needed=core.trades_needed(T['mean'],sd),
                level=core.evidence_level(len(xs),profit,T['mean'],T['t'],bar,sum(later)/len(later),clv_mean))

def evaluate(task):
    """Run one task through the pipeline. Never raises on a thin task: it says what is missing."""
    who=identify(task)
    out=dict(domain=who['domain'],confidence=who['confidence'],identified_by=who['reasons'],alternatives=who['alternatives'],
             steps=[],warnings=[],stake=0.0)
    if who['domain'] is None:
        out.update(verdict='NO TRADE YET',reason='The task does not name a market. Say which: '+', '.join(DOMAINS)+'.',rules=COMMON_RULES)
        return out
    D=DOMAINS[who['domain']]; out.update(label=D['label'],rules=COMMON_RULES+D['rules'],needs=D['needs'])
    if who['alternatives']: out['warnings'].append(f'Could also be {who["alternatives"][0]}: confirm the market before acting.')
    if not isinstance(task,dict):
        out.update(verdict='NO TRADE YET',reason='Only a description was given. Needed: '+'; '.join(D['needs'])+'.'); return out
    t=dict(task)
    try: F=D['frame'](t)
    except (TypeError,KeyError,ValueError,ZeroDivisionError):
        out.update(verdict='NO TRADE YET',reason='Not enough to price it. Needed: '+'; '.join(D['needs'])+'.'); return out
    be=core.breakeven(F['b'],F['cost']); out['warnings']+=F['notes']
    out['steps'].append(f'Price: pays {F["b"]:.2f} per 1 at risk; break-even {100*be:.1f}%; market probability {100*F["base"]:.1f}%; '
                        f'cost in the price {100*(be-F["base"]):.1f} points.')
    out.update(breakeven=be,base=F['base'],payoff=F['b'],expected_return_at_market=1.0+core.ev(F['base'],F['b'],F['cost']))
    # ---- probability: a number and a reason, or there is no trade yet
    p=t.get('p')
    if p is None or not str(t.get('why','')).strip():
        out.update(verdict='NO TRADE YET',reason='No probability of your own with a named reason. '
                   f'At the market probability this returns {out["expected_return_at_market"]:.2f} per 1 staked.')
        return out
    p=float(p); err=float(t.get('error',D['error'])); edge=p-be; move=p-F['base']
    out.update(p=p,error=err,edge=edge,move_from_base=move)
    out['steps'].append(f'Probability: yours {100*p:.1f}% against the market\'s {100*F["base"]:.1f}% ({100*move:+.1f} points), because: {t["why"]}.')
    out['steps'].append(f'Edge: {100*edge:+.1f} points over break-even; your error is about ±{100*err:.0f} points; '
                        f'expected return {1.0+core.ev(p,F["b"],F["cost"]):.2f} per 1 staked if you are right.')
    # ---- evidence: what the record of this kind of trade shows
    bar=max(3.0,core.t_bar(int(t.get('ideas_tested',1)))) if int(t.get('ideas_tested',1))>1 else 3.0
    R=_record(t.get('record'),bar,D['record_sd']); out['record']=R; lvl=R['level']
    names={0:'no record',1:'win rate only',2:'profit, not proven',3:f'edge over price at t ≥ {bar:.1f}',4:'proven, holding later, closing price agrees'}
    need=core.trades_needed(edge,math.sqrt(p*(1-p)))            # in probability points the spread of one trade is sqrt(p(1-p))
    out['steps'].append(f'Evidence: level {lvl} of 4 ({names[lvl]})'+(f'; {R["n"]} trades, result − price {100*R["mean"]:+.1f} points, t {R["t"]:+.1f}' if R['n'] else '')
                        +f'. An edge of {100*max(edge,0):.1f} points takes about {need:,.0f} independent trades to prove.' if edge>0 else f'Evidence: level {lvl} of 4 ({names[lvl]}).')
    # ---- first principles: what is checked and what is assumed
    assumed=[b['text'] for b in t.get('beliefs',[]) if not b.get('checked')]
    if lvl<3: assumed.insert(0,f'That your probability is right and the market\'s is wrong by {100*move:+.1f} points (no proven record of this).')
    out['assumptions']=assumed
    out['cheapest_test']=('Paper trade it: log the probability and the price before each trade, then grade result − price.' if lvl<2 else
                          'Keep the stake small and log the closing price: prices moving your way is the earliest sign it works.')
    # ---- decision
    caps=D['caps']; full=core.kelly(p,F['b'],F['cost']); out['kelly_full']=full
    if edge<=0: v,why='SKIP','Your own probability is below break-even: the position loses on average even if you are right.'
    elif edge<=err: v,why='SKIP',f'The edge ({100*edge:.1f} points) is inside your own error (±{100*err:.0f}): it is noise. Take it only for its price, not for the edge.'
    elif D['divergence_skip'] and move>D['divergence_skip']: v,why='SKIP',f'Your probability is {100*move:.0f} points above the market: in this market that has been an error, not value.'
    elif lvl<2: v,why='PAPER TRADE','The edge clears cost and error on paper, but nothing proves this kind of trade yet. Log it; any money on it is entertainment money.'
    elif lvl==2: v,why='SMALL','A lead, not proof: profit so far but t below the bar.'
    else: v,why='TRADE','The record shows an edge over the price at the bar.'
    stake=dict(SKIP=0.0).get(v,0.0)
    if v=='SMALL': stake=min(caps['kelly']*full,caps['lead'])
    if v=='TRADE': stake=min((0.5 if lvl==4 else caps['kelly'])*full,caps['position'])
    room=max(0.0,caps['theme']-float(t.get('theme_open',0.0)))
    if stake>room: stake=room; out['warnings'].append(f'Cut to the room left under the {100*caps["theme"]:.0f}% cap for one theme.')
    if move>0.15 and not D['divergence_skip'] and v!='SKIP': out['warnings'].append('You are more than 15 points from the market: be able to name the evidence that moved you.')
    out.update(verdict=v,reason=why,stake=stake,caps=caps)
    out['steps'].append(f'Size: full Kelly {100*full:.1f}% of the bankroll; stake {100*stake:.2f}%'
                        +(f' (caps: {100*caps["position"]:g}% a position, {100*caps["theme"]:g}% a theme, stop for the day after losing {100*caps["daily_loss"]:g}%).' if stake else ' (none).'))
    if t.get('bankroll') and stake: out['stake_amount']=stake*float(t['bankroll'])
    return out

def render(o):
    L=[f'Market: {o.get("label") or "not identified"}'+(f'  (confidence {o["confidence"]:.0%}; from {", ".join(o["identified_by"][:4])})' if o.get('domain') else ''),
       f'Verdict: {o["verdict"]}'+(f'  stake {100*o["stake"]:.2f}% of bankroll' if o.get('stake') else ''),f'Why: {o["reason"]}']
    L+=['  '+s for s in o['steps']]
    if o.get('assumptions'): L+=['Assumed, not checked:']+['  - '+a for a in o['assumptions']]
    if o.get('cheapest_test'): L.append('Cheapest test: '+o['cheapest_test'])
    if o['warnings']: L+=['Notes:']+['  - '+w for w in o['warnings']]
    L+=['Rules applied:']+['  - '+r for r in o['rules']]
    return '\n'.join(L)

def main(argv):
    if not argv or argv[0] in ('-h','--help'):
        print(__doc__ or open(__file__).read().split('import json')[0])
        for d,D in DOMAINS.items(): print(f'{d}: needs '+'; '.join(D['needs']))
        return 0
    raw=' '.join(argv)
    try: task=json.loads(raw)
    except ValueError: task=raw
    o=evaluate(task)
    print(render(o))
    return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
