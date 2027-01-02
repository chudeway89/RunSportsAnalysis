# Forecast scorecard (auto, 2027-01-02 12:56 UTC)

Grades the **3,257 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1977 | 0.5824 |
| Raw price (1/odds, margin left in) | 0.1985 | 0.5847 |
| Always the average win rate (71.1%) | 0.2053 | |

**Our own logged forecasts** (534 decided): Brier 0.2027 against the house's 0.2034 on the same legs; skill score +0.003 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,366 | 60 | 79.0% | 77.9% | +1.1pp ± 2.1 | +3.2pp | +1.0pp | +0.9pp / +1.4pp | -2.7% ± 2.7 | NOT SHOWN |
| 1.30-1.59 | 1,540 | 64 | 68.2% | 68.4% | -0.2pp ± 2.1 | +3.2pp | -0.2pp | -1.9pp / +2.2pp | -4.7% ± 3.0 | LOSING |
| 1.60-2.19 | 328 | 43 | 55.2% | 53.4% | +1.8pp ± 5.5 | +3.2pp | +1.6pp | +9.7pp / -3.5pp | -2.6% ± 9.5 | NOT SHOWN |
| 2.20-3.99 | 20 | 7 | 25.0% | 39.0% | -14.0pp ± 12.7 | +2.2pp | -4.7pp | -31.9pp / -10.9pp | -41.6% ± 30.1 | LOSING |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.1pp | -2.0 | never at this edge / 1,366 | +0.10pp (t +0.5, 56 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.4pp | -3.3 | never at this edge / 1,540 | +0.89pp (t +2.1, 98 legs) | 1 | 0.0% | none |
| 1.60-2.19 | -1.4pp | -0.5 | never at this edge / 328 | +0.04pp (t +0.1, 34 legs) | 1 | 0.0% | none |
| 2.20-3.99 | -16.2pp | -2.5 | never at this edge / 20 | collecting (4 legs) | 1 | 0.0% | none |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles, flat 1% on every leg under 2.20 | 65 | 0.77× | 0.62× | 0.94× | 25.6% | 39.1% | 98.2% |
| the tickets as played, 1% each | 75 | 0.01× | 0.01× | 0.03× | 98.8% | 99.4% | 100.0% |

The last row is what really happened: 559 settled tickets, 41 won, return -76% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 85 | 46.4% | 44.7% | 44.9% | -1.7pp ± 9.9 |
| 50-60% | 282 | 55.5% | 59.6% | 59.4% | +4.1pp ± 6.2 |
| 60-70% | 894 | 66.0% | 66.4% | 66.4% | +0.4pp ± 3.1 |
| 70-80% | 1,667 | 75.0% | 74.3% | 74.3% | -0.7pp ± 2.1 |
| 80-90% | 309 | 81.8% | 86.4% | 85.9% | +4.6pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

## 6. Early warnings

Skill is measured on our last 200 logged forecasts. A CUSUM adds up small daily drifts that the eye misses and alarms when they pass a level; set so that it rings about once in 520 days when nothing has changed.

| Signal | Sample | Now / alarm level | State |
|---|---|---|---|
| Our forecasts against the house (skill score) | 200 legs | +0.007 / warning below +0.020, stop at 0 | WARNING |
| CUSUM: selection beating the house | 65 days | 3.4 (peak 10.1) / 8 | ALARM first on 2026-12-22 |
| CUSUM: selection trailing the house | 65 days | 2.2 (peak 3.2) / 8 | quiet |
| CUSUM: prices moving our way (closing line value) | 192 legs | 8.8 (peak 19.2) / 10 | ALARM first on 2026-12-23 |

An alarm is a reason to look, not a result: "beating the house" or "prices moving our way" must still pass section 3 before any stake changes.

## 7. Forward test of the frozen rules (out of sample)

Legs posted from 2027-01-03 were chosen under rules fixed before any of them was played. The result stays sealed until 300 are decided, so it cannot be peeked at or stopped early; a rule change restarts it.

**Sealed:** 0 of 300 legs decided.

