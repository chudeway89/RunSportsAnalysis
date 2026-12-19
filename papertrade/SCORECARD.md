# Forecast scorecard (auto, 2026-12-19 22:13 UTC)

Grades the **3,517 decided legs** we put on tickets (`legs.jsonl`). 1,335 more were left out because their stored price and house probability disagree (post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1594 | 0.4876 |
| Raw price (1/odds, margin left in) | 0.1569 | 0.4798 |
| Always the average win rate (78.0%) | 0.1715 | |

**Our own logged forecasts** (108 decided): Brier 0.1918 against the house's 0.1918 on the same legs; skill score +0.000 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,770 | 63 | 86.6% | 82.5% | +4.1pp ± 2.1 | +3.1pp | +3.8pp | +5.5pp / +1.6pp | +1.0% ± 2.6 | LEAD |
| 1.30-1.59 | 1,182 | 62 | 75.0% | 68.1% | +6.9pp ± 3.0 | +3.4pp | +6.4pp | +8.1pp / +5.3pp | +5.2% ± 4.3 | LEAD |
| 1.60-2.19 | 433 | 57 | 62.8% | 52.6% | +10.2pp ± 4.8 | +3.5pp | +9.3pp | +12.6pp / +6.9pp | +11.4% ± 8.8 | LEAD |
| 2.20-3.99 | 127 | 46 | 40.9% | 34.6% | +6.4pp ± 8.0 | +3.5pp | +4.9pp | +3.1pp / +18.6pp | +6.5% ± 21.2 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | +0.9pp | +0.9 | 12,215 / 1,770 | +0.03pp (t +0.1, 24 legs) | 2 | 7.8% | 0.5% |
| 1.30-1.59 | +3.5pp | +2.3 | 1,210 / 1,182 | +0.01pp (t +0.0, 68 legs) | 2 | 11.2% | 0.5% |
| 1.60-2.19 | +6.7pp | +2.8 | 306 / 433 | collecting (12 legs) | 2 | 14.0% | 0.5% |
| 2.20-3.99 | +2.9pp | +0.7 | 1,474 / 127 | collecting (3 legs) | 2 | 3.9% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 63 | 1.53× | 1.29× | 1.84× | 3.2% | 6.0% | 0.0% |
| singles, flat 1% on every leg under 2.20 | 63 | 1.61× | 1.32× | 1.95× | 4.0% | 7.4% | 0.0% |
| the tickets as played, 1% each | 62 | 0.02× | 0.01× | 0.03× | 98.4% | 99.0% | 100.0% |

The last row is what really happened: 480 settled tickets, 28 won, return -83% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 20-30% | 40 | 26.1% | 27.5% | 29.5% | +1.4pp ± 13.3 |
| 30-40% | 65 | 36.3% | 41.5% | 42.0% | +5.2pp ± 12.1 |
| 40-50% | 153 | 45.7% | 53.6% | 53.5% | +7.9pp ± 11.2 |
| 50-60% | 332 | 55.4% | 67.5% | 67.3% | +12.1pp ± 6.0 |
| 60-70% | 689 | 65.7% | 74.0% | 73.9% | +8.4pp ± 3.9 |
| 70-80% | 1,347 | 75.3% | 78.2% | 78.1% | +2.9pp ± 2.5 |
| 80-90% | 549 | 83.6% | 91.1% | 90.8% | +7.5pp ± 3.5 |
| 90-100% | 341 | 95.2% | 98.5% | 98.0% | +3.3pp ± 1.1 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

