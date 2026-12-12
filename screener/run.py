"""Run the ten-step screen on SportyBet's football fixtures. Standalone: uses only feeds.py and score.py.

  python3 screener/run.py [--hours 48] [--min-odds 1.20] [--max-odds 0] [--shortlist 40] [--final 20]
                          [--news screener/news.json] [--out screener/out] [--saved page1.json ...]

Writes screener/out/<UTC date>/: report.md, final.csv, shortlist.csv, all_scored.csv.gz and picks.json
(picks.json is what grade.py settles afterwards).
"""
import argparse, csv, datetime, gzip, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feeds, score

SPORT = 'football'
LABEL = dict(HOME='Home win', AWAY='Away win', O15='Over 1.5', O25='Over 2.5', U25='Under 2.5', BTTS='Both teams score')
CRIT = ('form', 'venue', 'h2h', 'table', 'goals', 'avail')
COLS = ['ko_utc', 'league', 'fixture', 'pick', 'odds', 'house_p', 'score', 'score_minus_price', *CRIT,
        'pos_home', 'pos_away', 'n_h2h', 'missing', 'note', 'eid', 'market', 'specifier', 'outcome', 'sel']


def research(fx):
    """Steps 2-6 for one fixture: fetch the data and score every priced selection."""
    try:
        H = feeds.team_games(fx['hid'], fx['start'])
        A = feeds.team_games(fx['aid'], fx['start'])
        X = feeds.h2h_games(fx['hid'], fx['aid'], fx['start'])
        season = fx.get('season') or next((g['season'] for g in H if g['utid'] == fx['utid'] and g['season']), None)
        row_h, row_a = feeds.table_rows(season, fx['hid'], fx['aid'])
    except Exception as x:
        return fx, [], f'data error: {x}'
    HH, AA = [g for g in H if g['home']], [g for g in A if not g['home']]
    rows = []
    for sel, (odds, p, mid, spec, oid) in fx['prices'].items():
        c = score.criteria(sel, H, A, HH, AA, X, row_h, row_a, SPORT)
        news = fx.get('news') or {}
        adj = score.rest_adjust(sel, H, A, fx['start']) + float((news.get('adj') or {}).get(sel, 0))
        s, c = score.combine(c, adj)
        if s is None:
            continue
        missing = [k for k in CRIT if c.get(k) is None]
        rows.append(dict(
            ko_utc=datetime.datetime.fromtimestamp(fx['start'], datetime.timezone.utc).strftime('%m-%d %H:%M'),
            league=fx['league'], fixture=f"{fx['home']} v {fx['away']}", pick=LABEL[sel], odds=odds,
            house_p=round(100 * (p or 1 / odds / 1.07), 1), score=round(s, 1),
            score_minus_price=round(s - 100 * (p or 1 / odds / 1.07), 1),
            **{k: (None if c.get(k) is None else round(c[k], 1)) for k in CRIT},
            pos_home=(row_h or {}).get('pos'), pos_away=(row_a or {}).get('pos'), n_h2h=len(X),
            missing=' '.join(missing), note=news.get('note', ''), eid=fx['eid'], market=mid, specifier=spec,
            outcome=oid, sel=sel, veto=bool(news.get('veto'))))
    return fx, rows, None


def eliminate(row, a):
    """Step 8: why a scored selection is dropped, or None when it stays."""
    if row['veto']:
        return 'team-news veto'
    if row['form'] is None or row['venue'] is None:
        return 'too few recent matches'
    if row['h2h'] is None and row['table'] is None:
        return 'no head-to-head and no league table'
    if row['odds'] < a.min_odds:
        return f'odds under {a.min_odds:.2f}'
    if a.max_odds and row['odds'] > a.max_odds:
        return f'odds over {a.max_odds:.2f}'
    return None


def md_table(rows):
    head = ['#', 'KO (UTC)', 'League', 'Fixture', 'Pick', 'Odds', 'Price p', 'Score', 'Score − price',
            'Form', 'Venue', 'H2H', 'Table', 'Goals', 'Avail']
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    f = lambda v: '–' if v is None else f'{v:.0f}'
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {r['ko_utc']} | {r['league']} | {r['fixture']} | {r['pick']} | {r['odds']:.2f} | "
                   f"{r['house_p']:.0f}% | {r['score']:.1f} | {r['score_minus_price']:+.1f} | "
                   + ' | '.join(f(r[k]) for k in CRIT) + ' |')
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hours', type=float, default=48)
    ap.add_argument('--min-odds', type=float, default=1.20)
    ap.add_argument('--max-odds', type=float, default=0)
    ap.add_argument('--shortlist', type=int, default=40)
    ap.add_argument('--final', type=int, default=20)
    ap.add_argument('--news', default=os.path.join(feeds.HERE, 'news.json'))
    ap.add_argument('--out', default=os.path.join(feeds.HERE, 'out'))
    ap.add_argument('--threads', type=int, default=12)
    ap.add_argument('--source', choices=('sportybet', 'sportradar'), default='sportybet')
    ap.add_argument('--price-top', type=int, default=60)
    ap.add_argument('--price-pace', type=float, default=5)
    ap.add_argument('--sport', choices=('football', 'basketball'), default='football')
    ap.add_argument('--tag', default='', help='suffix of the output folder, e.g. -basketball')
    ap.add_argument('--exclude', nargs='*', default=[], help='picks.json files whose final-list fixtures are skipped')
    ap.add_argument('--saved', nargs='*', help='saved raw replies of the fixture list, instead of calling SportyBet')
    a = ap.parse_args()
    global SPORT
    SPORT = a.sport
    if SPORT == 'basketball':
        feeds.INCL_OT = True
        a.source = 'sportradar'                   # the SportyBet list path is football only
    log = lambda *x: print(*x, file=sys.stderr)

    news = json.load(open(a.news)) if os.path.exists(a.news) else {}
    if a.source == 'sportradar':                                                  # step 1, fallback source
        fixtures = feeds.fixtures_sportradar(a.hours, log=log, sport_id=2 if SPORT == 'basketball' else 1)
    else:
        fixtures = feeds.fixtures(a.hours, log=log, saved=a.saved)                # step 1
    skip = {p['eid'] for fn in a.exclude for p in json.load(open(fn))['picks'] if p['stage'] == 'final'}
    fixtures = [fx for fx in fixtures if fx['eid'] not in skip]
    for fx in fixtures:
        fx['news'] = news.get(fx['eid']) or news.get(f"{fx['home']} v {fx['away']}")
    priced_note, collected = '', len(fixtures)
    if a.source == 'sportradar':
        # No prices yet: score on statistics alone, then price only the strongest fixtures, slowly.
        blank = {s: (1.0, 0.0, '', '', '') for s in (score.BASKETBALL if SPORT == 'basketball' else score.SELECTIONS)}
        with ThreadPoolExecutor(a.threads) as ex:
            pre = list(ex.map(research, [dict(fx, prices=blank) for fx in fixtures]))
        best_pre = sorted(((max(r['score'] for r in rows), fx['eid']) for fx, rows, _ in pre
                           if rows and all(r['form'] is not None and r['venue'] is not None for r in rows)),
                          reverse=True)
        log(f'fixtures with enough data: {len(best_pre)}')
        by_id = {fx['eid']: fx for fx in fixtures}
        priced, tried, fails = [], 0, 0
        for _, eid in best_pre:
            if len(priced) >= a.price_top or fails >= 2:
                break
            tried += 1
            p = feeds.event_prices(eid, log)
            if p is None:
                fails += 1
                continue
            fails = 0
            if p:
                by_id[eid]['prices'] = p
                priced.append(by_id[eid])
                log(f'priced {len(priced)}: {by_id[eid]["home"]} v {by_id[eid]["away"]}')
            time.sleep(a.price_pace)
        priced_note = (f'Fixture list from Sportradar ({len(fixtures)} fixtures, {len(best_pre)} with enough data). '
                       f'Prices fetched for the {len(priced)} strongest by statistics ({tried} tried'
                       + (', stopped by the rate limit' if fails >= 2 else '') + ').')
        fixtures = priced
    with ThreadPoolExecutor(a.threads) as ex:                                     # steps 2-7
        done = list(ex.map(research, fixtures))
    scored = [r for _, rows, _ in done for r in rows]
    errors = sum(1 for _, _, err in done if err)
    log(f'scored selections: {len(scored)} on {sum(1 for _, rows, _ in done if rows)} fixtures; data errors {errors}')

    reasons, kept = {}, []
    for r in scored:                                                              # step 8
        why = eliminate(r, a)
        r['dropped'] = why or ''
        if why:
            reasons[why] = reasons.get(why, 0) + 1
        else:
            kept.append(r)
    best = {}
    for r in kept:                                                                # one selection per fixture
        if r['eid'] not in best or r['score'] > best[r['eid']]['score']:
            best[r['eid']] = r
    ranked = sorted(best.values(), key=lambda r: -r['score'])                     # step 9
    shortlist, final = ranked[:a.shortlist], ranked[:a.final]

    day = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
    out = os.path.join(a.out, day + a.tag)
    os.makedirs(out, exist_ok=True)
    def write(fn, rows, opener=open):
        with opener(os.path.join(out, fn), 'wt', newline='') as f:
            w = csv.DictWriter(f, COLS + ['dropped'], extrasaction='ignore')
            w.writeheader(); w.writerows(rows)
    write('all_scored.csv.gz', scored, gzip.open)
    write('shortlist.csv', shortlist)
    write('final.csv', final)
    stage = {r['eid'] + r['sel']: 'final' for r in final}
    picks = [dict({k: r[k] for k in COLS}, stage=stage.get(r['eid'] + r['sel'], 'shortlist' if r in shortlist else 'ranked'))
             for r in ranked]
    json.dump(dict(run_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
                   args=vars(a), sport=SPORT, picks=picks), open(os.path.join(out, 'picks.json'), 'w'), indent=0)

    joint = 1.0
    for r in final:
        joint *= r['house_p'] / 100
    mean = lambda k, rows: sum(r[k] for r in rows) / len(rows) if rows else 0
    rep = [f'# {SPORT.capitalize()} screen of {day} (next {a.hours:g} hours)', '', priced_note, '',
           '## Funnel', '',
           '| Step | Count |', '|---|---|',
           f'| 1. Fixtures collected | {collected} |',
           f'| 2–7. Fixtures with data, selections scored | {sum(1 for _, rows, _ in done if rows)} fixtures, {len(scored)} selections |',
           f'| 8. Selections left after elimination | {len(kept)} on {len(best)} fixtures |',
           f'| 8. Shortlist (best selection per fixture) | {len(shortlist)} |',
           f'| 9. Final ranked list | {len(final)} |', '',
           'Dropped at step 8: ' + ('; '.join(f'{k} {v}' for k, v in sorted(reasons.items(), key=lambda x: -x[1])) or 'none') + '.', '',
           '## Final list', '', md_table(final), '',
           '## Step 10: check against the odds', '',
           f'- Mean score of the final list: {mean("score", final):.1f}. Mean probability in the price: {mean("house_p", final):.1f}%.',
           f'- Selections where the score is below the price probability: {sum(1 for r in final if r["score_minus_price"] < 0)} of {len(final)}.',
           f'- All {len(final)} on one ticket: {100 * joint:.3g}% by the price (about 1 in {1 / joint:,.0f}).' if final else '',
           '- "Score − price" is the method\'s estimate minus the bookmaker\'s. A large positive gap more often means '
           'missing information (injuries, rotation, a weak league sample) than a mispriced match.', '',
           '## Rest of the shortlist', '', md_table(shortlist[a.final:]), '']
    open(os.path.join(out, 'report.md'), 'w').write('\n'.join(rep))
    log('written', out)


if __name__ == '__main__':
    main()
