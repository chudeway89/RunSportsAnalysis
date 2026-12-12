"""The scoring model: six criteria, each a 0-100 estimate that a selection wins, combined with fixed weights.

  form      30%  hit rate in both teams' last 5 and last 10 matches        (step 4)
  venue     20%  hit rate in the home team's home and the away team's away matches (step 5)
  h2h       15%  hit rate in the last six meetings, shrunk towards form when meetings are few (step 2)
  table     15%  league table: goals for and against per game, home and away splits (step 3)
  goals     15%  recent scoring and conceding averages of the last 10 matches (step 6)
  avail      5%  rest days and fixture congestion, plus optional manual team news (step 7)

Selections scored: HOME win, AWAY win, Over 1.5 (O15), Over 2.5 (O25), Under 2.5 (U25), both teams to score (BTTS).
Pure functions, no network.
"""
import math

WEIGHTS = dict(form=0.30, venue=0.20, h2h=0.15, table=0.15, goals=0.15, avail=0.05)
SELECTIONS = ('HOME', 'AWAY', 'O15', 'O25', 'U25', 'BTTS')

# Does the selection win, given the goals of the HOME team and the AWAY team?
WINS = dict(HOME=lambda h, a: h > a, AWAY=lambda h, a: a > h, O15=lambda h, a: h + a > 1.5,
            O25=lambda h, a: h + a > 2.5, U25=lambda h, a: h + a < 2.5, BTTS=lambda h, a: h > 0 and a > 0)


def poisson_probs(lh, la, top=10):
    """Probability of every selection when home and away goals are independent Poisson(lh), Poisson(la)."""
    ph = [math.exp(-lh) * lh ** k / math.factorial(k) for k in range(top + 1)]
    pa = [math.exp(-la) * la ** k / math.factorial(k) for k in range(top + 1)]
    out = dict.fromkeys(SELECTIONS, 0.0)
    for h in range(top + 1):
        for a in range(top + 1):
            for s in SELECTIONS:
                if WINS[s](h, a):
                    out[s] += ph[h] * pa[a]
    return out


def _rate(games, sel, as_home):
    """Share of `games` (own point of view) in which `sel` would have won.
    For HOME/AWAY the team plays the role given by `as_home`: the home team must win, the away team must lose,
    and the other way round."""
    if not games:
        return None
    if sel in ('HOME', 'AWAY'):
        backed = (sel == 'HOME') == as_home               # is this the team the selection backs?
        hits = [(g['gf'] > g['ga']) if backed else (g['gf'] < g['ga']) for g in games]
    else:
        hits = [WINS[sel](g['gf'], g['ga']) for g in games]
    return sum(hits) / len(hits)


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


BASKETBALL = ('HOME', 'AWAY')          # winner including overtime
MARGIN_SD = 12.0                       # spread of a basketball winning margin around its expectation, in points


def model_probs(lh, la, sport='football'):
    """Probability of each selection from the expected scores of the home and away team."""
    if sport == 'basketball':
        p = 0.5 * (1 + math.erf((lh - la) / MARGIN_SD / math.sqrt(2)))
        return dict(HOME=p, AWAY=1 - p)
    return poisson_probs(max(lh, 0.05), max(la, 0.05))


def criteria(sel, H, A, HH, AA, X, row_h, row_a, sport='football'):
    """The five statistical criteria (0-100, None when there is no data).
    H, A: last matches of the home and away team (newest first). HH: the home team's home matches.
    AA: the away team's away matches. X: head-to-head meetings from the home team's point of view."""
    c = {}
    # form: last 5 and last 10, equal weight, both teams
    if len(H) >= 6 and len(A) >= 6:
        c['form'] = 100 * _mean([_mean([_rate(G[:5], sel, home), _rate(G[:10], sel, home)])
                                 for G, home in ((H, True), (A, False))])
    else:
        c['form'] = None
    # venue: home team at home, away team away
    if len(HH) >= 3 and len(AA) >= 3:
        c['venue'] = 100 * _mean([_rate(HH[:8], sel, True), _rate(AA[:8], sel, False)])
    else:
        c['venue'] = None
    # head-to-head, shrunk towards form: two meetings count as much as the form figure
    if X and c['form'] is not None:
        c['h2h'] = (len(X) * 100 * _rate(X, sel, True) + 2 * c['form']) / (len(X) + 2)
    else:
        c['h2h'] = None
    # league table: goals per game, home/away split when each side has 3+ such games
    c['table'] = None
    try:                                                  # some tables carry no goals or points columns
        if row_h and row_a and row_h.get('total', 0) >= 5 and row_a.get('total', 0) >= 5:
            if row_h.get('home', 0) >= 3 and row_a.get('away', 0) >= 3:
                gh, ga = row_h['home'], row_a['away']
                lh = (row_h['goalsForHome'] / gh + row_a['goalsAgainstAway'] / ga) / 2
                la = (row_a['goalsForAway'] / ga + row_h['goalsAgainstHome'] / gh) / 2
            else:
                gh, ga = row_h['total'], row_a['total']
                lh = (row_h['goalsForTotal'] / gh + row_a['goalsAgainstTotal'] / ga) / 2
                la = (row_a['goalsForTotal'] / ga + row_h['goalsAgainstTotal'] / gh) / 2
            c['table'] = 100 * model_probs(lh, la, sport)[sel]
    except (KeyError, TypeError, ZeroDivisionError):
        c['table'] = None
    # goals: scoring and conceding averages of the last 10
    c['goals'] = None
    if len(H) >= 6 and len(A) >= 6:
        h10, a10 = H[:10], A[:10]
        lh = (_mean([g['gf'] for g in h10]) + _mean([g['ga'] for g in a10])) / 2
        la = (_mean([g['gf'] for g in a10]) + _mean([g['ga'] for g in h10])) / 2
        c['goals'] = 100 * model_probs(lh, la, sport)[sel]
    return c


def rest_adjust(sel, H, A, kickoff):
    """Points added to the availability criterion from rest and congestion (result selections only, +-10)."""
    if sel not in ('HOME', 'AWAY') or not H or not A:
        return 0.0
    def load(G):
        rest = min(max((kickoff - G[0]['uts']) / 86400, 2), 7)
        busy = sum(1 for g in G if kickoff - g['uts'] <= 10 * 86400)
        return rest, busy
    (rh, bh), (ra, ba) = load(H), load(A)
    adj = 2 * (rh - ra) - 3 * (bh - ba)
    return max(-10.0, min(10.0, adj if sel == 'HOME' else -adj))


def combine(c, avail_adjust=0.0):
    """Weighted score. A criterion without data is left out and the other weights are scaled up.
    Availability starts at the level of the other criteria (neutral) and moves by `avail_adjust`."""
    have = {k: v for k, v in c.items() if v is not None and k != 'avail'}
    if not have:
        return None, c
    base = sum(WEIGHTS[k] * v for k, v in have.items()) / sum(WEIGHTS[k] for k in have)
    c = dict(c, avail=max(0.0, min(100.0, base + avail_adjust)))
    total = sum(WEIGHTS[k] for k in have) + WEIGHTS['avail']
    return (sum(WEIGHTS[k] * v for k, v in have.items()) + WEIGHTS['avail'] * c['avail']) / total, c
