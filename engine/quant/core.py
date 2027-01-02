# MARKET-NEUTRAL STATISTICS (no network, standard library only).
# One set of tools for every market the agent works on: a sportsbook, a prediction market, shares, currencies, crypto.
# Every position is reduced to the same four numbers before anything else is done with it:
#   b     what is won per 1 put at risk
#   cost  what is paid per 1 at risk whatever happens (commission, spread, slippage); a bookmaker's margin is
#         already inside b, so its cost here is 0
#   base  the market's own probability that the position wins (the base rate to start from)
#   p     our probability
# From those: break-even probability, edge, Kelly share, and the sample needed to prove the edge.
import math,random,collections
from statistics import NormalDist
_N=NormalDist()

# ---- price and probability -------------------------------------------------------------------------------------------
def overround(prices):
    """Excess of the outcome prices over 100% (prices as probabilities: 1/odds, or cents/100)."""
    return sum(prices)-1.0
def devig(prices):
    """Fair probabilities that add up to 1. Spreads the margin evenly; more of it usually sits in the long shots."""
    s=sum(prices)
    return [p/s for p in prices]
def breakeven(b,cost=0.0):
    """Probability at which the position neither wins nor loses on average."""
    return (1.0+cost)/(1.0+b)
def ev(p,b,cost=0.0):
    """Expected profit per 1 at risk."""
    return p*b-(1.0-p)-cost
def random_walk_base(risk,reward):
    """Chance a price with no drift reaches the target before the stop: risk/(risk+reward). The base rate for a trade."""
    return risk/(risk+reward)
def digital_prob(spot,strike,vol_year,minutes_left):
    """Chance the price finishes above the strike (cash-or-nothing option, lognormal price): N(d2)."""
    t=minutes_left/525600.0; s=vol_year*math.sqrt(t)
    if s<=0: return 1.0 if spot>strike else 0.0 if spot<strike else 0.5
    return _N.cdf(math.log(spot/strike)/s-s/2.0)
def annualized(p,price,days):
    """Expected return per year of buying at `price` a contract we think is worth p, paid in `days`."""
    return (p/price)**(365.0/max(days,1e-9))-1.0
def log_odds_update(p,likelihood_ratio):
    """Bayes in log odds: move p by one piece of evidence with P(evidence|true)/P(evidence|false) = likelihood_ratio."""
    z=math.log(p/(1-p))+math.log(likelihood_ratio)
    return 1/(1+math.exp(-z))
def shrink_beta(wins,n,a=2.0,b=2.0):
    """Win rate pulled towards the prior: 7 of 10 with Beta(2,2) is 9/14 = 64.3%, not 70%."""
    return (wins+a)/(n+a+b)

# ---- models ----------------------------------------------------------------------------------------------------------
def elo_expect(ra,rb): return 1.0/(1.0+10**((rb-ra)/400.0))
def elo_update(ra,rb,score,k=20.0): return ra+k*(score-elo_expect(ra,rb))
def glicko_expect(r,r_opp,rd_opp):
    """Win chance when the opponent's rating is uncertain (rating deviation rd_opp): the gap counts for less."""
    q=math.log(10)/400.0; g=1.0/math.sqrt(1.0+3.0*q*q*rd_opp*rd_opp/math.pi**2)
    return 1.0/(1.0+10**(-g*(r-r_opp)/400.0))
def poisson_grid(lam_home,lam_away,rho=0.0,max_goals=12):
    """Score probabilities {(home goals, away goals): p}. rho is the Dixon-Coles correction to 0:0, 1:0, 0:1 and 1:1."""
    pois=lambda lam,k: lam**k*math.exp(-lam)/math.factorial(k)
    g={}
    for h in range(max_goals+1):
        for a in range(max_goals+1):
            tau=1.0
            if rho:
                if (h,a)==(0,0): tau=1-lam_home*lam_away*rho
                elif (h,a)==(0,1): tau=1+lam_home*rho
                elif (h,a)==(1,0): tau=1+lam_away*rho
                elif (h,a)==(1,1): tau=1-rho
            g[(h,a)]=pois(lam_home,h)*pois(lam_away,a)*tau
    s=sum(g.values())
    return {k:v/s for k,v in g.items()}
def grid_markets(g,line=2.5):
    return dict(home=sum(v for (h,a),v in g.items() if h>a),draw=sum(v for (h,a),v in g.items() if h==a),
                away=sum(v for (h,a),v in g.items() if h<a),over=sum(v for (h,a),v in g.items() if h+a>line))

# ---- grading forecasts -----------------------------------------------------------------------------------------------
def brier(f,o): return sum((a-b)**2 for a,b in zip(f,o))/len(f)
def logloss(f,o):
    t=0.0
    for a,b in zip(f,o):
        a=min(max(a,1e-6),1-1e-6); t-=math.log(a) if b else math.log(1-a)
    return t/len(f)
def skill(f_model,f_market,o):
    """Brier skill score against the market: above 0 the model beats the price, at 0 or below it does not."""
    bm=brier(f_market,o)
    return 1.0-brier(f_model,o)/bm if bm else 0.0
def calibration(f,o,bins=10):
    """[(said, happened, n)] per bin, and the expected calibration error."""
    B=collections.defaultdict(list)
    for a,b in zip(f,o): B[min(int(a*bins),bins-1)].append((a,b))
    rows=[(sum(a for a,_ in v)/len(v),sum(b for _,b in v)/len(v),len(v)) for _,v in sorted(B.items())]
    return rows,sum(abs(s-h)*n for s,h,n in rows)/len(f)
def psi(expected,actual):
    """Population stability index of two sets of bin shares: under 0.10 stable, 0.10-0.25 watch, above 0.25 stop."""
    t=0.0
    for e,a in zip(expected,actual):
        e=max(e,1e-6); a=max(a,1e-6); t+=(a-e)*math.log(a/e)
    return t

# ---- proof -----------------------------------------------------------------------------------------------------------
def tstat(xs,groups=None):
    """Mean, standard error and t of xs. With groups (a day, an event, a theme per value) the error is clustered:
    ten positions on one event count much closer to one than to ten."""
    n=len(xs)
    if n<2: return dict(mean=xs[0] if xs else 0.0,se=float('inf'),t=0.0,n=n,groups=n)
    m=sum(xs)/n
    if groups is None:
        sd=math.sqrt(sum((x-m)**2 for x in xs)/(n-1)); se=sd/math.sqrt(n); k=n
    else:
        tot=collections.defaultdict(float); cnt=collections.Counter(groups)
        for x,g in zip(xs,groups): tot[g]+=x
        k=len(tot)
        if k<2: return dict(mean=m,se=float('inf'),t=0.0,n=n,groups=k)
        se=math.sqrt(sum((tot[g]-m*cnt[g])**2 for g in tot)*k/(k-1))/n
    return dict(mean=m,se=se,t=m/se if se>0 else 0.0,n=n,groups=k)
def t_bar(ideas_tested,alpha=0.05,floor=2.0):
    """Bar on t after testing many ideas (Bonferroni): 1 idea 2.0, 100 ideas about 3.3."""
    return max(floor,_N.inv_cdf(1-alpha/max(ideas_tested,1)))
def trades_needed(edge,sd=0.45,z=2.33):
    """Independent trades needed to show an average edge at one-sided p<0.01. 3 points at sd 0.45: about 1,200."""
    return math.inf if edge<=0 else (z*sd/edge)**2
def years_needed(sharpe_year,t=2.0):
    """Years of returns needed for a yearly Sharpe ratio to reach t: 1.5 needs 1.8 years, 0.5 needs 16."""
    return math.inf if sharpe_year<=0 else (t/sharpe_year)**2
def evidence_level(n,profit,mean,t,bar,later_mean=None,clv_mean=None,min_n=30):
    """0 no record, 1 win rate only, 2 profit, 3 edge over price with t at the bar, 4 the same holding in the later
    half with the closing price moving our way."""
    if n<min_n: return 0
    if profit<=0: return 1
    if not (mean>0 and t>=bar): return 2
    if later_mean is not None and later_mean>0 and clv_mean is not None and clv_mean>0: return 4
    return 3
def cusum(xs,mu0=0.0,sd=1.0,k=0.5,h=5.0,direction='down'):
    """One-sided CUSUM of standardised values. 'down' alarms when the mean falls below mu0 (an edge decaying),
    'up' when it rises above it. k is half the shift to catch, in sd; h is the alarm level.
    -> dict(last, peak, alarm=index of the first alarm or None)."""
    s=0.0; peak=0.0; alarm=None; sign=-1.0 if direction=='down' else 1.0
    for i,x in enumerate(xs):
        s=max(0.0,s+sign*(x-mu0)/sd-k); peak=max(peak,s)
        if alarm is None and s>h: alarm=i
    return dict(last=s,peak=peak,alarm=alarm)

# ---- size ------------------------------------------------------------------------------------------------------------
def kelly(p,b,cost=0.0):
    """Share of the bankroll to put at risk that grows it fastest: p/L - q/W per unit, times the loss per unit L.
    Prediction market bought at c: b=(1-c)/c gives (p-c)/(1-c). Zero when there is no edge."""
    W=b-cost; L=1.0+cost
    if W<=0: return 0.0
    return max(0.0,(p/L-(1.0-p)/W)*L)
def kelly_continuous(mean,sd):
    """Kelly leverage for a return stream: mean/variance (same period for both)."""
    return max(0.0,mean/(sd*sd)) if sd>0 else 0.0
def position_size(equity,risk_fraction,stop_distance,value_per_unit=1.0):
    """Units to hold so that a stop-out loses risk_fraction of equity. Size comes from the stop, never from the
    margin a broker will lend."""
    return 0.0 if stop_distance<=0 else equity*risk_fraction/(stop_distance*value_per_unit)
def simulate(returns,stake,bets=None,paths=5000,seed=7):
    """Replay a record of returns per 1 at risk, drawn with replacement, staking a fixed share of the bankroll.
    The seed is fixed so a result can be repeated. Assumes the future looks like the record."""
    rnd=random.Random(seed); bets=bets or len(returns); fin=[]; dd=[]
    for _ in range(paths):
        bank=peak=1.0; worst=0.0
        for _ in range(bets):
            bank*=max(0.0,1.0+stake*rnd.choice(returns)); peak=max(peak,bank); worst=max(worst,1.0-bank/peak)
        fin.append(bank); dd.append(worst)
    fin.sort(); dd.sort(); q=lambda a,x:a[min(len(a)-1,int(x*len(a)))]
    return dict(median=q(fin,0.5),p5=q(fin,0.05),p95=q(fin,0.95),dd_median=q(dd,0.5),dd_1in20=q(dd,0.95),
                below_start=sum(f<1 for f in fin)/len(fin),seed=seed,paths=paths,bets=bets)
