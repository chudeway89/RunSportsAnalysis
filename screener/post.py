"""Turn ranked selections of a screen into a SportyBet booking code and verify it. Standalone.

  python3 screener/post.py <picks.json> <name> <ranks>      e.g.  ... core 1,2,3,5     or     ... full 1-20

Ranks are positions in the screen's ranked list. Legs that have kicked off are left out. The code is fetched back
and every leg's event, market, line and outcome is compared with what was intended. Appends to ticket.md beside
picks.json. A booking code is only a shareable slip: nothing is staked.
"""
import datetime, json, os, subprocess, sys, time

UA = 'Mozilla/5.0 (Linux; Android 12; SM-G991B)'
API = 'https://www.sportybet.com/api/ng/orders/share'


def call(*args):
    r = subprocess.run(['curl', '-s', '-m', '40', '-A', UA, *args], capture_output=True, text=True)
    return json.JSONDecoder().raw_decode(r.stdout)[0]


def main():
    fn, name, spec = sys.argv[1:4]
    doc = json.load(open(fn))
    sport_id = 'sr:sport:2' if doc.get('sport') == 'basketball' else 'sr:sport:1'
    ranks = []
    for part in spec.split(','):
        a, _, b = part.partition('-')
        ranks += range(int(a), int(b or a) + 1)
    year = doc['run_utc'][:4]
    def started(p):
        ko = datetime.datetime.strptime(f"{year}-{p['ko_utc']}", '%Y-%m-%d %H:%M').replace(tzinfo=datetime.timezone.utc)
        return ko.timestamp() < time.time() + 300
    legs = [doc['picks'][i - 1] for i in ranks]
    gone = [p['fixture'] for p in legs if started(p)]
    legs = [p for p in legs if not started(p)]
    sel = [dict(eventId=p['eid'], marketId=p['market'], outcomeId=p['outcome'], productId=3, sportId=sport_id,
                **({'specifier': p['specifier']} if p['specifier'] else {})) for p in legs]
    d = call('-H', 'Content-Type: application/json', '-X', 'POST', '-d',
             json.dumps(dict(selections=sel, stake=100, orderType=1)), API)
    if str(d.get('bizCode')) != '10000':
        sys.exit(f'post failed: {d.get("message")}')
    code = d['data']['shareCode']
    time.sleep(4)
    got = {o['eventId']: o for o in (call(f'{API}/{code}').get('data') or {}).get('outcomes') or []}
    odds = joint = 1.0
    rows, notes = [], [f'left out, already started: {x}' for x in gone]
    for p in legs:
        o = got.get(p['eid'])
        if not o:
            notes.append(f"NOT ON THE CODE: {p['fixture']}")
            continue
        m = o['markets'][0]
        oc = m['outcomes'][0]
        same = (str(m['id']) == p['market'] and (m.get('specifier') or '') == p['specifier']
                and str(oc['id']) == p['outcome'] and len(m['outcomes']) == 1)
        od, pr = float(oc['odds']), float(oc.get('probability') or 0)
        odds, joint = odds * od, joint * pr
        if not same:
            notes.append(f"WRONG LEG: {p['fixture']}")
        if o.get('bookingStatus') != 'Booked':
            notes.append(f"{p['fixture']}: booking status {o.get('bookingStatus')}")
        if abs(od - p['odds']) > 0.03:
            notes.append(f"{p['fixture']}: odds moved {p['odds']:.2f} -> {od:.2f}")
        rows.append(f"| {p['ko_utc']} | {p['fixture']} | {p['pick']} | {od:.2f} | {100 * pr:.0f}% |")
    out = [f'## {name}: {code}', '',
           f'{len(rows)} legs, odds {odds:.2f}, win chance by the price {100 * joint:.2f}% (about 1 in {1 / joint:.1f}).',
           '', *[f'- {n}' for n in notes], '', '| KO (UTC) | Fixture | Pick | Odds | Price p |', '|---|---|---|---|---|',
           *rows, '']
    with open(os.path.join(os.path.dirname(fn), 'ticket.md'), 'a') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
