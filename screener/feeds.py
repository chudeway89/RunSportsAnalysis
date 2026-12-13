"""Data feeds for the standalone screener. Standard library only; nothing is imported from engine/.

SportyBet  -> the fixture list with 1X2, Over/Under and GG/NG prices (step 1 and step 10).
Sportradar -> each team's recent matches, head-to-head meetings and league tables (steps 2-6).
Every Sportradar reply is cached on disk under screener/cache/ (not committed).
"""
import hashlib, json, os, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
SPORTY = 'https://www.sportybet.com/api/ng/factsCenter/pcUpcomingEvents'
GISMO = 'https://stats.fn.sportradar.com/betradar/en/Europe:Berlin/gismo/'
UA = 'Mozilla/5.0 (Linux; Android 12; SM-G991B)'
INCL_OT = False        # True for basketball: results and prices include overtime
VIRTUAL = ('srl', 'simulated', 'esoccer', 'virtual', 'cyber', 'ebasket')


def _curl(url, timeout=30):
    r = subprocess.run(['curl', '-s', '-L', '-m', str(timeout), '-A', UA, url], capture_output=True, text=True)
    return json.JSONDecoder().raw_decode(r.stdout)[0]      # SportyBet appends trailing data


def _page(page, log, waits=(120, 300, 600, 900)):
    """One page of SportyBet's upcoming football list. Waits long on a rate limit: asking again lengthens the ban."""
    url = f'{SPORTY}?sportId=sr:sport:1&marketId=1,18,29&pageSize=100&pageNum={page}'
    for wait in (*waits, 0):
        try:
            d = _curl(url)
        except Exception:
            d = None
        if d and str(d.get('bizCode')) == '10000':
            return d
        if wait:
            log(f'page {page}: {(d or {}).get("message", "no reply")}; waiting {wait}s')
            time.sleep(wait)
    raise RuntimeError(f'SportyBet fixture page {page} failed; the list would be incomplete')


def fixtures(hours, now=None, log=print, saved=None, waits=(120, 300, 600, 900)):
    """Every real football fixture kicking off in the next `hours` hours, with its prices.
    `saved`: files holding raw replies of the list endpoint, read instead of calling SportyBet."""
    now = now or time.time()
    lo, hi = (now + 10 * 60) * 1000, (now + hours * 3600) * 1000
    out, seen = [], set()
    def replies():
        if saved:
            for fn in saved:
                yield json.JSONDecoder().raw_decode(open(fn).read())[0]
            return
        for page in range(1, 80):
            yield _page(page, log, waits)
            time.sleep(3.0)
    for d in replies():
        tournaments = (d.get('data') or {}).get('tournaments') or []
        if not tournaments:
            break
        for t in tournaments:
            for e in t.get('events', []):
                st = e.get('estimateStartTime', 0)
                if e['eventId'] in seen or not lo <= st <= hi or e.get('status', 0) != 0:
                    continue
                seen.add(e['eventId'])
                cat = ((e.get('sport') or {}).get('category') or {})
                tour = cat.get('tournament') or {}
                league = f"{cat.get('name', '')} / {tour.get('name', t.get('name', ''))}"
                text = f"{league} {e['homeTeamName']} {e['awayTeamName']}".lower()
                if any(v in text for v in VIRTUAL):
                    continue                               # simulated matches are not real teams
                out.append(dict(eid=e['eventId'], start=st // 1000, league=league,
                                utid=str(tour.get('id', '')).split(':')[-1],
                                home=e['homeTeamName'], away=e['awayTeamName'],
                                hid=str(e.get('homeTeamId', '')).split(':')[-1],
                                aid=str(e.get('awayTeamId', '')).split(':')[-1],
                                prices=_prices(e.get('markets') or [])))
    log(f'fixtures collected: {len(out)}')
    return out


def fixtures_sportradar(hours, now=None, log=print, sport_id=1):
    """The same fixture list from Sportradar's daily schedule, without prices (used when SportyBet's list is
    rate-limited). Prices are added later, per fixture, with event_prices()."""
    import datetime
    now = now or time.time()
    lo, hi = now + 10 * 60, now + hours * 3600
    out, seen = [], set()
    day = datetime.datetime.fromtimestamp(lo, datetime.timezone.utc).date()
    last = datetime.datetime.fromtimestamp(hi, datetime.timezone.utc).date()
    while day <= last + datetime.timedelta(days=1):         # the feed's days are Berlin days
        data = gismo(f'sport_matches/{sport_id}/{day.isoformat()}', 1800) or {}
        for cat in (data.get('sport') or {}).get('realcategories') or []:
            for tour in cat.get('tournaments') or []:
                league = f"{cat.get('name', '')} / {tour.get('name', '')}"
                for m in tour.get('matches') or []:
                    uts = (m.get('_dt') or {}).get('uts') or 0
                    t = m.get('teams') or {}
                    h, a = t.get('home') or {}, t.get('away') or {}
                    if m['_id'] in seen or not lo <= uts <= hi or (m.get('status') or {}).get('_id', 0) != 0:
                        continue
                    if m.get('postponed') or m.get('canceled') or any(v in league.lower() for v in VIRTUAL):
                        continue
                    seen.add(m['_id'])
                    out.append(dict(eid=f"sr:match:{m['_id']}", start=uts, league=league,
                                    utid=str(m.get('_utid', '')), season=str(m.get('_seasonid') or ''),
                                    home=h.get('name', ''), away=a.get('name', ''), hid=_uid(h), aid=_uid(a),
                                    prices={}))
        day += datetime.timedelta(days=1)
    log(f'fixtures collected (Sportradar schedule): {len(out)}')
    return out


def event_prices(eid, log=print):
    """Prices of one fixture from SportyBet's event endpoint: {} when it is not offered, None when rate-limited."""
    url = f'https://www.sportybet.com/api/ng/factsCenter/event?eventId={eid}&productId=3'
    for wait in (90, 240, 0):
        try:
            d = _curl(url, 60)
        except Exception:
            d = None
        code = str((d or {}).get('bizCode'))
        if code == '10000':
            data = d.get('data') or {}
            return _prices(data.get('markets') or []) if data.get('status', 0) == 0 else {}
        if code != '19411' and d is not None:
            return {}                                       # SportyBet does not list this fixture
        if wait:
            log(f'{eid}: rate-limited; waiting {wait}s')
            time.sleep(wait)
    return None


def _prices(markets):
    """{selection: (odds, house probability, marketId, specifier, outcomeId)} for the six selections scored."""
    want = {('1', None, 'Home'): 'HOME', ('1', None, 'Away'): 'AWAY',
            ('18', 'total=1.5', 'Over 1.5'): 'O15', ('18', 'total=2.5', 'Over 2.5'): 'O25',
            ('18', 'total=2.5', 'Under 2.5'): 'U25', ('29', None, 'Yes'): 'BTTS'}
    if INCL_OT:
        want = {('219', None, 'Home'): 'HOME', ('219', None, 'Away'): 'AWAY'}
    out = {}
    for m in markets:
        if m.get('status', 0) != 0:
            continue
        for o in m.get('outcomes') or []:
            sel = want.get((str(m['id']), m.get('specifier') or None, o.get('desc')))
            if sel and o.get('isActive', 1):
                try:
                    out[sel] = (float(o['odds']), float(o.get('probability') or 0), str(m['id']),
                                m.get('specifier') or '', str(o['id']))
                except (TypeError, ValueError):
                    pass
    return out


def gismo(endpoint, maxage=12 * 3600):
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, hashlib.md5(endpoint.encode()).hexdigest() + '.json')
    if os.path.exists(fn) and time.time() - os.path.getmtime(fn) < maxage:
        try:
            return json.load(open(fn))
        except Exception:
            pass
    for attempt in range(3):
        try:
            doc = _curl(GISMO + endpoint, 25)['doc'][0]
            if doc.get('event') == 'exception':
                return None
            json.dump(doc.get('data'), open(fn, 'w'))
            return doc.get('data')
        except Exception:
            time.sleep(1 + attempt)
    return None


def _score(m):
    """90-minute score of a finished match as (home goals, away goals), else None."""
    if m.get('canceled') or m.get('postponed') or m.get('walkover'):
        return None
    ft = {} if INCL_OT else (m.get('periods') or {}).get('ft') or {}
    r = m.get('result') or {}
    if INCL_OT and r.get('home') is not None:
        return int(r['home']), int(r['away'])
    h, a = (ft.get('home'), ft.get('away')) if ft.get('home') is not None else (r.get('home'), r.get('away'))
    if h is None or a is None:
        return None
    if ft.get('home') is None and r.get('period') in ('ot', 'ap'):
        return None                                        # only an after-extra-time score is known
    return int(h), int(a)


def _uid(team):
    return str(team.get('uid') or team.get('_id') or '')


def team_games(uid, before, n=20):
    """A team's finished matches before `before` (unix seconds), newest first, from its own point of view."""
    out = []
    for m in (gismo(f'stats_team_lastx/{uid}/{n}') or {}).get('matches') or []:
        sc = _score(m)
        uts = (m.get('time') or {}).get('uts') or 0
        if sc is None or not uts or uts >= before:
            continue
        home = _uid((m.get('teams') or {}).get('home') or {}) == str(uid)
        out.append(dict(uts=uts, home=home, gf=sc[0] if home else sc[1], ga=sc[1] if home else sc[0],
                        utid=str(m.get('_utid', '')), season=str(m.get('_seasonid', ''))))
    out.sort(key=lambda g: -g['uts'])
    return out


def h2h_games(hid, aid, before, n=6):
    """The last `n` meetings of the two teams, from the point of view of the team `hid`."""
    out = []
    for m in (gismo(f'stats_team_versusrecent/{hid}/{aid}', 24 * 3600) or {}).get('matches') or []:
        sc = _score(m)
        uts = (m.get('time') or {}).get('uts') or 0
        if sc is None or not uts or uts >= before:
            continue
        home = _uid((m.get('teams') or {}).get('home') or {}) == str(hid)
        out.append(dict(uts=uts, home=home, gf=sc[0] if home else sc[1], ga=sc[1] if home else sc[0]))
    out.sort(key=lambda g: -g['uts'])
    return out[:n]


def table_rows(season, hid, aid):
    """League-table rows of both teams (same table), or (None, None)."""
    if not season:
        return None, None
    for t in (gismo(f'stats_season_tables/{season}', 6 * 3600) or {}).get('tables') or []:
        rows = {_uid(r.get('team') or {}): r for r in t.get('tablerows') or []}
        if str(hid) in rows and str(aid) in rows:
            return rows[str(hid)], rows[str(aid)]
    return None, None


def result(eid):
    """90-minute score of a played fixture ('sr:match:N'), or None while it is unsettled."""
    m = (gismo(f"match_info/{eid.split(':')[-1]}", 1800) or {}).get('match') or {}
    st = (m.get('status') or {}).get('name')
    if st not in ('Ended', 'AET', 'AP'):
        return None
    return _score(m)


def missing_players(eid, hid, aid):
    """Injured and suspended players from Sportradar: (home out, away out, covered).
    A player listed as missing counts 1, a doubtful one 0.5. Only the larger leagues are covered."""
    d = gismo(f"match_missingplayers/{eid.split(':')[-1]}", 3 * 3600)
    if not isinstance(d, dict):
        return 0.0, 0.0, False
    out = {str(hid): 0.0, str(aid): 0.0}
    for p in d.get('players') or []:
        team = str((p.get('uniqueteam') or {}).get('_id', ''))
        st = p.get('status') or {}
        if team in out:
            out[team] += 1.0 if st.get('missing') else 0.5 if st.get('doubtful') else 0.0
    return out[str(hid)], out[str(aid)], True


RESULTS = os.path.join(HERE, 'out', 'results.json')


def load_results():
    """Final scores already seen, {event id: [home, away]}: kept on disk so that settling never depends on the
    feed still serving an old match."""
    try:
        return json.load(open(RESULTS))
    except Exception:
        return {}


def settle_all(eids, incl_ot=False, threads=12):
    """Scores for the given events, from the store first and the feed for the rest; saves what is new."""
    global INCL_OT
    from concurrent.futures import ThreadPoolExecutor
    store = load_results()
    todo = sorted({e for e in eids if e not in store})
    before, INCL_OT = INCL_OT, incl_ot
    try:
        with ThreadPoolExecutor(threads) as ex:
            for eid, r in zip(todo, ex.map(result, todo)):
                if r is not None:
                    store[eid] = list(r)
    finally:
        INCL_OT = before
    os.makedirs(os.path.dirname(RESULTS), exist_ok=True)
    json.dump(store, open(RESULTS, 'w'), sort_keys=True)
    return {e: store[e] for e in eids if e in store}
