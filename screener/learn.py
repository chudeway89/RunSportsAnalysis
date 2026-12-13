"""Learn from every settled screen. Standalone.

  python3 screener/learn.py        -> screener/learned.json (read by run.py) and screener/out/LEARNED.md

It settles every selection the screens ever scored, including the ones that were eliminated, and asks two things
of each sport:

1. Does a criterion know something the price does not?  Fit  result = price + sum of b_k x (criterion_k - price).
   b = 0 means the price already contains that criterion; b = 1 means the criterion is right and the price wrong.
2. Does a selection type win more or less often than its price says?

A number is used by run.py only when it is "learned": enough fixtures, at least three standard errors from zero
(errors clustered by fixture), and the same sign in the first and the second half of the history. Until then every
b is 0 and the ranking stays on the fixed weights. Learned values are shrunk towards zero by sample size.
"""
import csv, glob, gzip, json, math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feeds, score

MIN_FIXTURES_B, MIN_FIXTURES_CLASS, Z, SHRINK, AVOID_PP = 400, 300, 3.0, 400, -3.0


def load():
    """Every scored selection, first sighting only, as dicts with sport and run folder."""
    rows, seen = [], set()
    for fn in sorted(glob.glob(os.path.join(feeds.HERE, 'out', '*', 'all_scored.csv.gz')),
                     key=lambda f: json.load(open(os.path.join(os.path.dirname(f), 'picks.json')))['run_utc']):
        doc = json.load(open(os.path.join(os.path.dirname(fn), 'picks.json')))
        sport = doc.get('sport', 'football')
        for r in csv.DictReader(gzip.open(fn, 'rt')):
            if (r['eid'], r['sel']) in seen:
                continue
            seen.add((r['eid'], r['sel']))
            rows.append(dict(r, sport=sport, run=doc['run_utc']))
    return rows


def solve(A, b):
    """Solve A x = b for a small symmetric matrix (Gaussian elimination with pivoting)."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            for j in range(i, n + 1):
                M[k][j] -= f * M[i][j]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def fit(rows, ridge=1e-6):
    """Least squares of (won - price) on (criterion - price), all in probability units.
    Returns ({criterion: (b, standard error)}, fixtures). Standard errors are clustered by fixture."""
    K = score.CRITERIA
    X, y, g = [], [], []
    for r in rows:
        X.append([(float(r[k]) - r['p']) / 100 if r[k] not in ('', None) else 0.0 for k in K])
        y.append(r['won'] - r['p'] / 100)
        g.append(r['eid'])
    n = len(K)
    XtX = [[sum(x[i] * x[j] for x in X) + (ridge if i == j else 0) for j in range(n)] for i in range(n)]
    if not X or any(XtX[i][i] <= ridge * 2 for i in range(n)):
        return {}, len(set(g))
    beta = solve(XtX, [sum(x[i] * t for x, t in zip(X, y)) for i in range(n)])
    by = {}
    for x, t, e in zip(X, y, g):                         # per-fixture sums of x * residual
        res = t - sum(b * v for b, v in zip(beta, x))
        s = by.setdefault(e, [0.0] * n)
        for i in range(n):
            s[i] += x[i] * res
    meat = [[sum(s[i] * s[j] for s in by.values()) for j in range(n)] for i in range(n)]
    inv = [solve(XtX, [1.0 if i == j else 0.0 for i in range(n)]) for j in range(n)]       # columns of the inverse
    inv = [[inv[j][i] for j in range(n)] for i in range(n)]
    cov = [[sum(inv[i][a] * meat[a][b] * inv[b][j] for a in range(n) for b in range(n)) for j in range(n)] for i in range(n)]
    return {k: (beta[i], math.sqrt(max(cov[i][i], 0.0))) for i, k in enumerate(K)}, len(by)


def main():
    rows = load()
    res = {}
    for sport in sorted({r['sport'] for r in rows}):
        res.update(feeds.settle_all([r['eid'] for r in rows if r['sport'] == sport], incl_ot=sport == 'basketball'))
    done = []
    for r in rows:
        if r['eid'] in res:
            r['p'], r['won'] = float(r['house_p']), float(score.WINS[r['sel']](*res[r['eid']]))
            done.append(r)
    learned = {}
    rep = ['# What the screener has learned', '',
           f'{len(done)} of {len(rows)} scored selections are settled. A value is used only when it is learned: at least '
           f'{MIN_FIXTURES_B} fixtures ({MIN_FIXTURES_CLASS} for a selection type), {Z:g} standard errors from zero, and the '
           'same sign in both halves of the history.', '']
    for sport in sorted({r['sport'] for r in done}):
        D = [r for r in done if r['sport'] == sport]
        order = sorted({(r['run'], r['eid']) for r in D})
        first = {e for _, e in order[:len(order) // 2]}
        full, nfix = fit(D)
        early, _ = fit([r for r in D if r['eid'] in first])
        late, _ = fit([r for r in D if r['eid'] not in first])
        L = learned.setdefault(sport, dict(b={}, **{'class': {}}, avoid=[], fixtures=nfix))
        rep += [f'## {sport.capitalize()}: {len(D)} selections on {nfix} fixtures', '',
                '### Does a criterion beat the price?', '',
                '| Criterion | b | SE | z | Early / late | Weight used |', '|---|---|---|---|---|---|']
        for k in score.CRITERIA:
            if k not in full:
                rep.append(f'| {k} | – | – | – | – | 0 |')
                continue
            b, se = full[k]
            z = b / se if se else 0.0
            eb, lb = early.get(k, (0, 0))[0], late.get(k, (0, 0))[0]
            ok = nfix >= MIN_FIXTURES_B and abs(z) >= Z and eb * lb > 0 and eb * b > 0
            used = b * nfix / (nfix + SHRINK) if ok else 0.0
            if ok:
                L['b'][k] = round(used, 4)
            rep.append(f'| {k} | {b:+.3f} | {se:.3f} | {z:+.1f} | {eb:+.2f} / {lb:+.2f} | {used:.3f} |')
        rep += ['', '### Does a selection type beat its price?', '',
                '| Selection | Fixtures | Win rate | Price implied | Actual − price | z | Flat-stake return | Correction used |',
                '|---|---|---|---|---|---|---|---|']
        for sel in sorted({r['sel'] for r in D}):
            S = [r for r in D if r['sel'] == sel]
            n = len(S)
            act, imp = sum(r['won'] for r in S) / n, sum(r['p'] for r in S) / n / 100
            se = math.sqrt(max(imp * (1 - imp), 1e-9) / n)
            z = (act - imp) / se
            h1 = [r for r in S if r['eid'] in first]
            h2 = [r for r in S if r['eid'] not in first]
            d = lambda T: (sum(r['won'] for r in T) - sum(r['p'] for r in T) / 100) / len(T) if T else 0.0
            ok = n >= MIN_FIXTURES_CLASS and abs(z) >= Z and d(h1) * d(h2) > 0
            used = 100 * (act - imp) * n / (n + SHRINK) if ok else 0.0
            if ok:
                L['class'][sel] = round(used, 2)
                if used <= AVOID_PP:
                    L['avoid'].append(sel)
            roi = sum(float(r['odds']) * r['won'] for r in S) / n - 1
            rep.append(f'| {sel} | {n} | {100 * act:.1f}% | {100 * imp:.1f}% | {100 * (act - imp):+.1f}pp | {z:+.1f} | '
                       f'{100 * roi:+.1f}% | {used:+.1f}pp |')
        rep += ['', '### Is the score itself calibrated?', '',
                '| Score band | Selections | Win rate | Mean score | Price implied |', '|---|---|---|---|---|']
        for lo, hi in ((0, 40), (40, 55), (55, 70), (70, 80), (80, 90), (90, 101)):
            S = [r for r in D if lo <= float(r['score']) < hi]
            if S:
                rep.append(f"| {lo}–{min(hi, 100)} | {len(S)} | {100 * sum(r['won'] for r in S) / len(S):.1f}% | "
                           f"{sum(float(r['score']) for r in S) / len(S):.1f} | {sum(r['p'] for r in S) / len(S):.1f}% |")
        rep.append('')
        used_any = L['b'] or L['class']
        rep += ['Learned so far: ' + (json.dumps({k: v for k, v in L.items() if k != 'fixtures'}) if used_any else
                                      'nothing yet. The ranking stays on the fixed weights.'), '']
    json.dump(learned, open(os.path.join(feeds.HERE, 'learned.json'), 'w'), indent=1, sort_keys=True)
    open(os.path.join(feeds.HERE, 'out', 'LEARNED.md'), 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()
