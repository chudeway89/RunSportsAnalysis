"""Settle every past screen and ticket and report how the method did. Standalone.

  python3 screener/grade.py            -> screener/out/RESULTS.md

Selections: by stage (final list, shortlist) and by score band: settled, wins, win rate, the win rate the price
implied, and the return of a flat one-unit stake at the recorded odds. Tickets: every code post.py created.
"""
import glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feeds, score

HEAD = ('| Group | Settled | Won | Win rate | Price implied | Mean score | Flat-stake return |\n'
        '|---|---|---|---|---|---|---|')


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
    picks, tickets = [], []
    for fn in sorted(glob.glob(os.path.join(out, '*', 'picks.json'))):
        doc = json.load(open(fn))
        folder = os.path.dirname(fn)
        sport = doc.get('sport', 'football')
        picks += [dict(p, day=os.path.basename(folder), sport=sport) for p in doc['picks'] if p['stage'] != 'ranked']
        tfn = os.path.join(folder, 'tickets.json')
        if os.path.exists(tfn):
            tickets += [dict(t, sport=sport, day=os.path.basename(folder)) for t in json.load(open(tfn))]
    res = {}
    for sport in ('football', 'basketball'):
        ids = [p['eid'] for p in picks if p['sport'] == sport]
        ids += [l['eid'] for t in tickets if t['sport'] == sport for l in t['legs']]
        res.update(feeds.settle_all(ids, incl_ot=sport == 'basketball'))
    won = lambda leg: None if leg['eid'] not in res else bool(score.WINS[leg['sel']](*res[leg['eid']]))
    done = [dict(p, won=won(p)) for p in picks if won(p) is not None]
    rep = ['# Screener results', '', f'{len(done)} of {len(picks)} listed selections settled.', '']
    for sport in sorted({r['sport'] for r in done}):
        D = [r for r in done if r['sport'] == sport]
        rep += [f'## {sport.capitalize()} selections by stage', '', HEAD,
                line('final', [r for r in D if r['stage'] == 'final']),
                line('shortlist', [r for r in D if r['stage'] == 'shortlist']),
                '', f'## {sport.capitalize()} selections by score band', '', HEAD]
        for lo, hi in ((0, 60), (60, 70), (70, 80), (80, 90), (90, 101)):
            rep.append(line(f'{lo}–{min(hi, 100)}', [r for r in D if lo <= r['score'] < hi]))
        rep += ['', f'## {sport.capitalize()} final lists by screen', '', HEAD]
        for day in sorted({r['day'] for r in D}):
            rep.append(line(day, [r for r in D if r['day'] == day and r['stage'] == 'final']))
        rep.append('')
    rep += ['## Tickets', '', '| Code | Screen | Name | Legs | Odds | Chance by the price | Won | Lost | Open | Result |',
            '|---|---|---|---|---|---|---|---|---|---|']
    staked = returned = 0
    for t in tickets:
        r = [won(l) for l in t['legs']]
        w, l, o = r.count(True), r.count(False), r.count(None)
        state = 'LOST' if l else 'open' if o else 'WON'
        if state != 'open':
            staked += 1
            returned += t['odds'] if state == 'WON' else 0
        rep.append(f"| {t['code']} | {t['day']} | {t['name']} | {len(t['legs'])} | {t['odds']:.2f} | "
                   f"1 in {1 / t['joint']:.1f} | {w} | {l} | {o} | {state} |")
    if staked:
        rep += ['', f'Settled tickets: {staked}. One unit on each returned {returned:.2f} units '
                    f'({100 * (returned / staked - 1):+.0f}%).']
    open(os.path.join(out, 'RESULTS.md'), 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()
