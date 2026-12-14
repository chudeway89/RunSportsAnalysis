"""Run the ten-step screen on football or basketball fixtures. Standalone: uses only feeds.py and score.py.

  python3 screener/run.py [--sport football|basketball] [--hours 24] [--source auto|sportybet|sportradar]

Writes screener/out/<UTC date>_<HHMM>_<sport>[tag]/: report.md, final.csv, shortlist.csv, all_scored.csv.gz and
picks.json. grade.py settles the picks afterwards; learn.py turns the settled history into screener/learned.json,
which the next run reads. Every option below has a default; `--help` lists them.
"""
import argparse, csv, datetime, gzip, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feeds, score

SPORT = 'football'
LEARNED = {}
LABEL = dict(HOME='Home win', AWAY='Away win', O15='Over 1.5', O25='Over 2.5', U25='Under 2.5', BTTS='Both teams score')
CRIT = ('form', 'venue', 'h2h', 'table', 'goals', 'avail')
COLS = ['ko_utc', 'league', 'fixture', 'pick', 'odds', 'house_p', 'score', 'score_minus_price', 'learned_p', *CRIT,
        'pos_home', 'pos_away', 'n_h2h', 'out_home', 'out_away', 'news', 'missing', 'note', 'eid', 'market',
        'specifier', 'outcome', 'sel']
# Women's, youth, reserve and friendly fixtures: thin data and unpredictable line-ups.
SIDE_CLASS = re.compile(r"\b(women|femin\w*|femen\w*|frauen|ladies|u1[5-9]|u2[0-3]|youth|reserves?|"
                        r"friendl\w*|amistos\w*)\b|\(w\)| ii$| b$", re.I)


def side_class(league, fixture):
    return any(SIDE_CLASS.search(x.strip()) for x in [league, *fixture.split(' v ')])


def research(fx):
    """Steps 2-7 for one fixture: fetch the data and score every priced selection."""
    try:
        H = feeds.team_games(fx['hid'], fx['start'])
        A = feeds.team_games(fx['aid'], fx['start'])
        X = feeds.h2h_games(fx['hid'], fx['aid'], fx['start'])
        season = fx.get('season') or next((g['season'] for g in H if g['utid'] == fx['utid'] and g['season']), None)
        row_h, row_a = feeds.table_rows(season, fx['hid'], fx['aid'])
        out_h, out_a, covered = feeds.missing_players(fx['eid'], fx['hid'], fx['aid'])
    except Exception as x:
        return fx, [], f'data error: {x}'
    HH, AA = [g for g in H if g['home']], [g for g in A if not g['home']]
    news = fx.get('news') or {}
    rows = []
    for sel, (odds, p, mid, spec, oid) in fx['prices'].items():
        c = score.criteria(sel, H, A, HH, AA, X, row_h, row_a, SPORT)
        adj = (score.rest_adjust(sel, H, A, fx['start']) + score.absence_adjust(sel, out_h, out_a)
               + float((news.get('adj') or {}).get(sel, 0)))
        s, c = score.combine(c, adj)
        if s is None:
            continue
        house = 100 * (p or 1 / odds / 1.07)
        rows.append(dict(
            ko_utc=datetime.datetime.fromtimestamp(fx['start'], datetime.timezone.utc).strftime('%m-%d %H:%M'),
            league=fx['league'], fixture=f"{fx['home']} v {fx['away']}", pick=LABEL[sel], odds=odds,
            house_p=round(house, 1), score=round(s, 1), score_minus_price=round(s - house, 1),
            learned_p=round(score.learned_p(house, c, SPORT, sel, LEARNED), 1),
            **{k: (None if c.get(k) is None else round(c[k], 1)) for k in CRIT},
            pos_home=(row_h or {}).get('pos'), pos_away=(row_a or {}).get('pos'), n_h2h=len(X),
            out_home=out_h if covered else None, out_away=out_a if covered else None,
            news='manual' if news else 'feed' if covered else 'none',
            missing=' '.join(k for k in CRIT if c.get(k) is None), note=news.get('note', ''), eid=fx['eid'],
            market=mid, specifier=spec, outcome=oid, sel=sel, veto=bool(news.get('veto'))))
    return fx, rows, None


def eliminate(row, a):
    """Step 8: why a scored selection is dropped, or None when it stays."""
    if row['veto']:
        return 'team-news veto'
    if not a.keep_side_classes and side_class(row['league'], row['fixture']):
        return "women's, youth, reserve or friendly fixture"
    if row['form'] is None or row['venue'] is None:
        return 'too few recent matches'
    if row['table'] is None and not a.allow_no_table:
        return 'no league table (cup tie or new season)'
    if row['h2h'] is None and row['table'] is None:
        return 'no head-to-head and no league table'
    if row['odds'] < a.min_odds:
        return f'odds under {a.min_odds:.2f}'
    if a.max_odds and row['odds'] > a.max_odds:
        return f'odds over {a.max_odds:.2f}'
    if row['score_minus_price'] > a.max_gap:
        return f'score more than {a.max_gap:g} above the price (likely missing information)'
    if row['score_minus_price'] < -a.min_support:
        return f'score more than {a.min_support:g} below the price'
    if row['sel'] in ((LEARNED.get(SPORT) or {}).get('avoid') or []):
        return 'selection type that has lost against the price (learned)'
    return None


def md_table(rows):
    head = ['#', 'KO (UTC)', 'League', 'Fixture', 'Pick', 'Odds', 'Price p', 'Score', 'Score − price', 'Learned p',
            'Form', 'Venue', 'H2H', 'Table', 'Goals', 'Avail', 'Out (H–A)']
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    f = lambda v: '–' if v is None else f'{v:.0f}'
    for i, r in enumerate(rows, 1):
        absent = '–' if r['out_home'] is None else f"{r['out_home']:g}–{r['out_away']:g}"
        out.append(f"| {i} | {r['ko_utc']} | {r['league']} | {r['fixture']} | {r['pick']} | {r['odds']:.2f} | "
                   f"{r['house_p']:.0f}% | {r['score']:.1f} | {r['score_minus_price']:+.1f} | {r['learned_p']:.1f}% | "
                   + ' | '.join(f(r[k]) for k in CRIT) + f' | {absent} |')
    return '\n'.join(out)


def collect(a, log):
    """Step 1. Returns (fixtures with prices, how many were collected, a note on the source)."""
    basketball = SPORT == 'basketball'
    selections = score.BASKETBALL if basketball else score.SELECTIONS
    if not basketball and a.source in ('auto', 'sportybet'):
        try:
            waits = (60,) if a.source == 'auto' else (120, 300, 600, 900)
            fx = feeds.fixtures(a.hours, log=log, saved=a.saved, waits=waits)
            return fx, len(fx), f'Fixture list and prices from SportyBet ({len(fx)} fixtures).'
        except RuntimeError as x:
            if a.source == 'sportybet':
                raise
            log(f'{x}; falling back to the Sportradar schedule')
    fixtures = feeds.fixtures_sportradar(a.hours, log=log, sport_id=2 if basketball else 1)
    # No prices yet: score on statistics alone, then price only the strongest fixtures, slowly.
    blank = {s: (1.0, 0.0, '', '', '') for s in selections}
    with ThreadPoolExecutor(a.threads) as ex:
        pre = list(ex.map(research, [dict(fx, prices=blank) for fx in fixtures]))
    order = sorted(((max(r['score'] for r in rows), fx['eid']) for fx, rows, _ in pre
                    if rows and all(r['form'] is not None and r['venue'] is not None for r in rows)), reverse=True)
    log(f'fixtures with enough data: {len(order)}')
    by_id = {fx['eid']: fx for fx in fixtures}
    priced, tried, fails = [], 0, 0
    for _, eid in order:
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
    note = (f'Fixture list from Sportradar ({len(fixtures)} fixtures, {len(order)} with enough data). '
            f'Prices fetched from SportyBet for the {len(priced)} strongest by statistics ({tried} tried'
            + (', stopped by the rate limit' if fails >= 2 else '') + ').')
    return priced, len(fixtures), note


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sport', choices=('football', 'basketball'), default='football')
    ap.add_argument('--hours', type=float, default=24, help='screen fixtures kicking off within this many hours')
    ap.add_argument('--source', choices=('auto', 'sportybet', 'sportradar'), default='auto',
                    help='auto: SportyBet list, falling back to the Sportradar schedule when it is rate-limited')
    ap.add_argument('--min-odds', type=float, default=1.20)
    ap.add_argument('--max-odds', type=float, default=0)
    ap.add_argument('--max-gap', type=float, default=15, help='drop when the score is this far above the price')
    ap.add_argument('--min-support', type=float, default=10, help='drop when the score is this far below the price')
    ap.add_argument('--max-type-share', type=float, default=0.4, help='largest share of a list from one selection type')
    ap.add_argument('--max-per-league', type=int, default=2)
    ap.add_argument('--allow-no-table', action='store_true', help='keep cup ties and fixtures without a league table')
    ap.add_argument('--keep-side-classes', action='store_true', help="keep women's, youth, reserve and friendly fixtures")
    ap.add_argument('--rank', choices=('auto', 'score', 'learned'), default='auto',
                    help='auto: by the learned probability once learn.py has found something, else by the score')
    ap.add_argument('--shortlist', type=int, default=40)
    ap.add_argument('--final', type=int, default=20)
    ap.add_argument('--news', default=os.path.join(feeds.HERE, 'news.json'))
    ap.add_argument('--learned', default=os.path.join(feeds.HERE, 'learned.json'))
    ap.add_argument('--out', default=os.path.join(feeds.HERE, 'out'))
    ap.add_argument('--tag', default='', help='suffix of the output folder')
    ap.add_argument('--exclude', nargs='*', default=[], help='picks.json files whose final-list fixtures are skipped')
    ap.add_argument('--threads', type=int, default=12)
    ap.add_argument('--price-top', type=int, default=60)
    ap.add_argument('--price-pace', type=float, default=5)
    ap.add_argument('--saved', nargs='*', help='saved raw replies of the SportyBet list, instead of calling it')
    a = ap.parse_args()
    global SPORT, LEARNED
    SPORT = a.sport
    feeds.INCL_OT = SPORT == 'basketball'
    LEARNED = json.load(open(a.learned)) if os.path.exists(a.learned) else {}
    log = lambda *x: print(*x, file=sys.stderr, flush=True)
    started = datetime.datetime.now(datetime.timezone.utc)

    news = json.load(open(a.news)) if os.path.exists(a.news) else {}
    fixtures, collected, source_note = collect(a, log)                            # step 1
    skip = {p['eid'] for fn in a.exclude for p in json.load(open(fn))['picks'] if p['stage'] == 'final'}
    fixtures = [fx for fx in fixtures if fx['eid'] not in skip]
    for fx in fixtures:
        fx['news'] = news.get(fx['eid']) or news.get(f"{fx['home']} v {fx['away']}")
    with ThreadPoolExecutor(a.threads) as ex:                                     # steps 2-7
        done = list(ex.map(research, fixtures))
    scored = [r for _, rows, _ in done for r in rows]
    log(f'scored selections: {len(scored)} on {sum(1 for _, rows, _ in done if rows)} fixtures; '
        f'data errors {sum(1 for _, _, err in done if err)}')

    reasons, kept = {}, []
    for r in scored:                                                              # step 8
        r['dropped'] = eliminate(r, a) or ''
        if r['dropped']:
            reasons[r['dropped']] = reasons.get(r['dropped'], 0) + 1
        else:
            kept.append(r)
    L = LEARNED.get(SPORT) or {}
    use_learned = a.rank == 'learned' or (a.rank == 'auto' and bool(L.get('b') or L.get('class')))
    key = (lambda r: r['learned_p']) if use_learned else (lambda r: r['score'])
    # Basketball has only home and away winners, which are not one correlated bet: no type cap there.
    caps = dict(max_type_share=0 if SPORT == 'basketball' else a.max_type_share, max_per_league=a.max_per_league)
    final = score.pick_capped(kept, a.final, key, **caps)                         # step 9
    final_ids = {r['eid'] for r in final}
    rest = score.pick_capped([r for r in kept if r['eid'] not in final_ids], a.shortlist - len(final), key, **caps)
    shortlist = final + rest

    out = os.path.join(a.out, f"{started:%Y-%m-%d_%H%M}_{SPORT}{a.tag}")
    os.makedirs(out, exist_ok=True)
    def write(fn, rows, opener=open):
        with opener(os.path.join(out, fn), 'wt', newline='') as f:
            w = csv.DictWriter(f, COLS + ['dropped'], extrasaction='ignore')
            w.writeheader(); w.writerows(rows)
    write('all_scored.csv.gz', scored, gzip.open)
    write('shortlist.csv', shortlist)
    write('final.csv', final)
    picks = ([dict({k: r[k] for k in COLS}, stage='final') for r in final]
             + [dict({k: r[k] for k in COLS}, stage='shortlist') for r in rest])
    json.dump(dict(run_utc=started.isoformat(timespec='seconds'), args=vars(a), sport=SPORT,
                   ranked_by='learned probability' if use_learned else 'score', picks=picks),
              open(os.path.join(out, 'picks.json'), 'w'), indent=0)

    joint = 1.0
    for r in final:
        joint *= r['house_p'] / 100
    mean = lambda k, rows: sum(r[k] for r in rows) / len(rows) if rows else 0
    types = {}
    for r in final:
        types[r['pick']] = types.get(r['pick'], 0) + 1
    fed = sum(1 for r in final if r['news'] != 'none')
    rep = [f'# {SPORT.capitalize()} screen of {started:%Y-%m-%d %H:%M} UTC (next {a.hours:g} hours)', '', source_note,
           f'Ranked by the {"learned probability" if use_learned else "score"}.', '',
           '## Funnel', '', '| Step | Count |', '|---|---|',
           f'| 1. Fixtures collected | {collected} |',
           f'| 2–7. Fixtures with data, selections scored | {sum(1 for _, rows, _ in done if rows)} fixtures, {len(scored)} selections |',
           f'| 8. Selections left after elimination | {len(kept)} on {len({r["eid"] for r in kept})} fixtures |',
           f'| 8. Shortlist | {len(shortlist)} |',
           f'| 9. Final ranked list | {len(final)} |', '',
           'Dropped at step 8: ' + ('; '.join(f'{k} {v}' for k, v in sorted(reasons.items(), key=lambda x: -x[1])) or 'none') + '.',
           '', '## Final list', '', md_table(final), '',
           '"Out (H–A)" is the number of injured or suspended players of the home and away team (a doubtful player '
           'counts half); "–" means the feed does not cover the league.', '',
           '## Step 10: check against the odds', '',
           f'- Mean score of the final list: {mean("score", final):.1f}. Mean probability in the price: {mean("house_p", final):.1f}%.',
           f'- Selection types: {", ".join(f"{k} {v}" for k, v in sorted(types.items(), key=lambda x: -x[1])) or "none"}.',
           f'- Team news from the feed or the news file: {fed} of {len(final)} selections.',
           (f'- All {len(final)} on one ticket: {100 * joint:.3g}% by the price (about 1 in {1 / joint:,.0f}).' if final else ''),
           '', '## Rest of the shortlist', '', md_table(rest), '']
    open(os.path.join(out, 'report.md'), 'w').write('\n'.join(rep))
    log('written', out)
    print(out)


if __name__ == '__main__':
    main()
