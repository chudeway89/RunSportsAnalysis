# Forecast scorecard (auto, 2026-12-23 18:05 UTC)

Grades the **3,616 decided legs** we put on tickets (`legs.jsonl`). 1,387 more were left out because their stored price and house probability disagree (post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1591 | 0.4872 |
| Raw price (1/odds, margin left in) | 0.1564 | 0.4792 |
| Always the average win rate (78.2%) | 0.1706 | |

**Our own logged forecasts** (188 decided): Brier 0.1663 against the house's 0.1671 on the same legs; skill score +0.005 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,797 | 67 | 86.5% | 82.4% | +4.1pp ± 2.1 | +3.1pp | +3.8pp | +5.2pp / +2.2pp | +1.1% ± 2.6 | LEAD |
| 1.30-1.59 | 1,248 | 66 | 75.6% | 68.2% | +7.4pp ± 3.0 | +3.3pp | +6.9pp | +7.6pp / +7.1pp | +6.0% ± 4.2 | LEAD |
| 1.60-2.19 | 438 | 57 | 62.8% | 52.6% | +10.2pp ± 4.8 | +3.5pp | +9.3pp | +12.7pp / +6.4pp | +11.4% ± 8.7 | LEAD |
| 2.20-3.99 | 128 | 46 | 40.6% | 34.5% | +6.1pp ± 7.9 | +3.5pp | +4.7pp | +3.4pp / +17.0pp | +5.7% ± 21.0 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | +1.0pp | +0.9 | 10,826 / 1,797 | +0.06pp (t +0.3, 36 legs) | 2 | 8.2% | 0.5% |
| 1.30-1.59 | +4.1pp | +2.7 | 906 / 1,248 | +0.35pp (t +1.2, 101 legs) | 2 | 13.2% | 0.5% |
| 1.60-2.19 | +6.7pp | +2.8 | 305 / 438 | collecting (15 legs) | 2 | 14.0% | 0.5% |
| 2.20-3.99 | +2.7pp | +0.7 | 1,772 / 128 | collecting (4 legs) | 2 | 3.6% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 67 | 1.60× | 1.34× | 1.91× | 3.2% | 5.8% | 0.0% |
| singles, flat 1% on every leg under 2.20 | 67 | 1.74× | 1.41× | 2.14× | 3.8% | 7.1% | 0.0% |
| the tickets as played, 1% each | 65 | 0.02× | 0.01× | 0.04× | 98.1% | 99.0% | 100.0% |

The last row is what really happened: 502 settled tickets, 36 won, return -75% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 20-30% | 41 | 26.2% | 26.8% | 28.9% | +0.6pp ± 13.0 |
| 30-40% | 65 | 36.3% | 41.5% | 42.0% | +5.2pp ± 12.1 |
| 40-50% | 155 | 45.6% | 53.5% | 53.5% | +7.9pp ± 11.0 |
| 50-60% | 334 | 55.4% | 67.4% | 67.2% | +12.0pp ± 6.0 |
| 60-70% | 726 | 65.7% | 74.5% | 74.4% | +8.8pp ± 3.9 |
| 70-80% | 1,400 | 75.2% | 78.5% | 78.4% | +3.3pp ± 2.5 |
| 80-90% | 553 | 83.6% | 91.1% | 90.8% | +7.5pp ± 3.5 |
| 90-100% | 341 | 95.2% | 98.5% | 98.0% | +3.3pp ± 1.1 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

