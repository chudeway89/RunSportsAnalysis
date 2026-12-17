# Forecast scorecard (auto, 2026-12-17 03:27 UTC)

Grades the **3,328 decided legs** we put on tickets (`legs.jsonl`). 1,189 more were left out because their stored price and house probability disagree (post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1571 | 0.4819 |
| Raw price (1/odds, margin left in) | 0.1545 | 0.4736 |
| Always the average win rate (78.4%) | 0.1692 | |

**Our own logged forecasts** (23 decided): Brier 0.1886 against the house's 0.1900 on the same legs; skill score +0.007 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,717 | 60 | 87.0% | 82.7% | +4.3pp ± 2.2 | +3.1pp | +4.0pp | +5.8pp / +2.0pp | +1.4% ± 2.6 | LEAD |
| 1.30-1.59 | 1,075 | 59 | 75.0% | 68.0% | +7.0pp ± 3.3 | +3.4pp | +6.4pp | +8.6pp / +4.9pp | +5.3% ± 4.7 | LEAD |
| 1.60-2.19 | 408 | 55 | 63.0% | 52.6% | +10.4pp ± 5.2 | +3.5pp | +9.4pp | +12.9pp / +7.0pp | +11.7% ± 9.4 | LEAD |
| 2.20-3.99 | 123 | 46 | 41.5% | 34.4% | +7.1pp ± 8.2 | +3.4pp | +5.3pp | +4.2pp / +16.8pp | +8.2% ± 21.8 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | +1.2pp | +1.2 | 6,940 / 1,717 | collecting (1 legs) | 2 | 9.7% | 0.5% |
| 1.30-1.59 | +3.6pp | +2.2 | 1,261 / 1,075 | collecting (2 legs) | 2 | 11.4% | 0.5% |
| 1.60-2.19 | +6.8pp | +2.6 | 318 / 408 | collecting (1 legs) | 2 | 14.2% | 0.5% |
| 2.20-3.99 | +3.7pp | +0.9 | 942 / 123 | collecting (0 legs) | 2 | 4.8% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 60 | 1.53× | 1.29× | 1.85× | 3.3% | 6.0% | 0.0% |
| singles, flat 1% on every leg under 2.20 | 60 | 1.60× | 1.31× | 1.97× | 4.0% | 7.5% | 0.0% |
| the tickets as played, 1% each | 56 | 0.03× | 0.02× | 0.04× | 97.5% | 98.5% | 100.0% |

The last row is what really happened: 435 settled tickets, 27 won, return -81% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 20-30% | 40 | 26.1% | 27.5% | 29.5% | +1.4pp ± 13.3 |
| 30-40% | 64 | 36.3% | 42.2% | 42.6% | +5.9pp ± 12.5 |
| 40-50% | 144 | 45.8% | 54.9% | 54.7% | +9.1pp ± 11.7 |
| 50-60% | 313 | 55.4% | 67.4% | 67.2% | +12.0pp ± 6.3 |
| 60-70% | 636 | 65.6% | 73.7% | 73.6% | +8.1pp ± 4.2 |
| 70-80% | 1,253 | 75.4% | 78.8% | 78.7% | +3.4pp ± 2.7 |
| 80-90% | 536 | 83.7% | 91.2% | 90.9% | +7.6pp ± 3.6 |
| 90-100% | 341 | 95.2% | 98.5% | 98.0% | +3.3pp ± 1.1 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

