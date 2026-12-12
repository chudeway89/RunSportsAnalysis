"""Settle every past screen and report how the method did. Standalone.

  python3 screener/grade.py            -> screener/out/RESULTS.md

For each picks.json under screener/out/ it looks up the 90-minute result of every ranked selection and reports,
by stage (final list, shortlist, rest) and by score band: selections settled, wins, win rate, the win rate the
price implied, and the return of a flat one-unit stake at the recorded odds.
"""
import glob, json, os, sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feeds, score


def settle(pick):
    r = feeds.result(pick['eid'])
    return None if r is None else bool(score.WINS[pick['sel']](*r))


def line(name, rows):
    n = len(rows)
    if not n:
        return f'| {name} | 0 | – | – | – | – | – |'
    wins = sum(r['won'] for r in rows)
    roi = sum(r['odds'] if r['won'] else 0 for r in rows) / n - 1
    return (f"| {name} | {n} | {wins} | {100 * wins / n:.1f}% | {sum(r['house_p'] for r in rows) / n:.1f}% | "
            f"{sum(r['score'] for r in rows) / n:.1f} | {100 * roi:+.1f}% |")


def main():
    out = os.path.join(feeds.HERE, 'out')
    picks, res = [], []
    for fn in sorted(glob.glob(os.path.join(out, '*', 'picks.json'))):
        day = os.path.basename(os.path.dirname(fn))
        doc = json.load(open(fn))
        feeds.INCL_OT = doc.get('sport') == 'basketball'      # basketball settles including overtime
        batch = [dict(p, day=day) for p in doc['picks']]
        with ThreadPoolExecutor(12) as ex:
            res += list(ex.map(settle, batch))
        picks += batch
    done = [dict(p, won=w) for p, w in zip(picks, res) if w is not None]
    head = '| Group | Settled | Won | Win rate | Price implied | Mean score | Flat-stake return |\n|---|---|---|---|---|---|---|'
    rep = ['# Screener results', '', f'{len(done)} of {len(picks)} ranked selections settled.', '', '## By stage', '', head]
    for st in ('final', 'shortlist', 'ranked'):
        rep.append(line(st, [r for r in done if r['stage'] == st]))
    rep += ['', '## By score band (all ranked selections)', '', head]
    for lo, hi in ((0, 50), (50, 60), (60, 70), (70, 80), (80, 101)):
        rep.append(line(f'{lo}–{min(hi, 100)}', [r for r in done if lo <= r['score'] < hi]))
    rep += ['', '## By day (final list)', '', head]
    for day in sorted({r['day'] for r in done}):
        rep.append(line(day, [r for r in done if r['day'] == day and r['stage'] == 'final']))
    open(os.path.join(out, 'RESULTS.md'), 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()
