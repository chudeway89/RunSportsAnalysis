# Ideas tested (count them all, including the ones that failed)

The more ideas we test, the better the best one looks by luck alone. This list is the count behind the bar of t ≥ 3 in
`SCORECARD.md`. Add a line for every new rule, market or model that is tried, **before** looking at its result, and fill in
the outcome later. Never delete a failed idea.

| # | Idea | First tested | Result | Evidence level (1–4) |
|---|---|---|---|---|
| 1 | Our own statistical model against the closing price (v5) | Oct 2026 | Lost to the market | – |
| 2 | Simple rules on 54k historical matches | Oct 2026 | None beats the closing price | – |
| 3 | 408 → 1,314 market slices on the full tape (`learn.py`) | Nov 2026 | 22 small corrections survive, none profitable alone | 3 (as corrections, not as bets) |
| 4 | Automated last-10 form blended into the price | Nov 2026 | Weight 0 in football, basketball and hockey | – |
| 5 | Team corners home (900300) singles | Nov 2026 | +4% on 1,396 picks, model no better than the house | 2 |
| 6 | Corners 166, cards, away corners, basketball handicaps (own models) | Nov 2026 | Fail | – |
| 7 | Web research as a probability | Oct 2026 | No signal except as a veto at the extremes | – |
| 8 | Leg selection under 2.20 staked as singles | Nov 2026 | +5% return, t 1.3 to 2.8 by band: a lead | 2 |
| 9 | Accumulators of 13+ legs | Jun 2026 | About 1 win in 300 tickets | – |
| 10 | Trims of user codes (remove 5/10/15) | Oct 2026 | 0 wins in about 45 | – |
| 11 | Draw accumulators | Nov 2026 | 13% hit rate against 31% priced | – |
| 12 | 82 hand-written leg rules (L1–L82) | Jun–Nov 2026 | Most were reactions to variance; survivors are in CLAUDE.md §5 | 1–2 |
| 13 | NHL legs on tickets (favourite incl. OT, regulation win-or-draw, +1.5, Over 4.5), picked on goalie and rest news | 15 Dec 2026 | Open: first ticket G4GC1V | 1 |
| 14 | Shots-on-target luck (goals minus SoT-expected goals, last 10, for and against) against the opening price: 1X2 and Over 2.5 | 24 Dec 2026 | Fails: z 2.0–2.2 on two past seasons (below 3), 0.3 this season; no out-of-sample gain | – |
| 15 | Expected-goals luck (goals minus xG, last 10), same markets, this season only | 24 Dec 2026 | No signal (z ≤ 1 both halves); one season only | – |
| 16 | Separate home and away form (venue last-8 goal difference minus overall) against the opening price | 24 Dec 2026 | Nothing (|z| ≤ 1.2) | – |
| 17 | First/second-half goal shares per team for first-half and second-half totals, against what the full-match price implies | 24 Dec 2026 | Nothing reliable (past z 0.1–1.4) | – |
| 18 | Referee average and team fouls for total cards, against our team-average cards model | 24 Dec 2026 | Referee z 7.0 and fouls z 4.0 improve our cards model out of sample (log loss −0.0069 ± 0.0056); not yet tested against card prices | – |
| 19 | Whole-tape panel: 2,596 calibration slices out of sample; 44 derivative-market families against a model of the main prices; 32 slices of our own legs | 24 Dec 2026 | 0 profitable slices; 0 mispriced families; our legs +0.4pp (t 0.65). The +6pp edge of idea 8 was a filter artefact and is withdrawn | – |
| 20 | Short tickets: 3 legs at 1.30–1.50 v 1.60–2.10; football match-winner legs v refund-on-draw legs (win rate and cost, not a claim of profit) | 27 Dec 2026 | 1.30–1.50: pays 2.71x, wins 35.5% ± 2.2, return 0.92 ± 0.05. 1.60–2.10: 6.09x, 14.8% ± 0.7, 0.83 ± 0.04. Match winners v refund lines: too noisy to call (30 days) | Shape adopted as C8/C9; no edge claimed |
| 21 | Trim order by our rules and research v by the bookmaker's lowest probability: compare the legs each order cuts and keeps, first case MXTFTU (needs many codes before it means anything) | 27 Dec 2026 | open |  |
| 22 | CUSUM alarms on the scorecard: daily (result − house p) up and down, and closing line value per leg; rolling skill of our last 200 forecasts (`scorecard.py` section 6) | 2 Jan 2027 | Monitoring, not a rule. First run (seen before this line was written): "beating the house" alarmed 22 Dec and has since fallen back (3.4 against a level of 8); closing line value alarmed 23 Dec (192 legs). Both measure against the house probability or the posting price, not against the margin, and match the known December lean; neither changes a stake | 1 |
| 23 | Forward test of the frozen rules (C1–C9 as of 2 Jan 2027): result − price on every leg posted from 3 Jan 2027, sealed until 300 are decided (`scorecard.py` section 7). Pass: t ≥ 3 one-sided | 2 Jan 2027 | open, sealed |  |
| 24 | One decision pipeline for every market (`engine/quant`): sports betting, prediction markets, shares, currencies, crypto. No record exists outside sports betting, so every non-sports verdict starts at evidence level 0 (paper trade) | 2 Jan 2027 | open: nothing to grade yet |  |

Pass rule for 14–18, fixed before looking: the signal needs |z| ≥ 3 on the two past seasons (standard errors clustered by day), the same
sign this season, and a better out-of-sample log loss. For 14–16 it must also return a profit on bets chosen by the model at the average
opening price. xG (15) has one season only, so it is split at 15 November and can reach evidence level 1–2 at most.
