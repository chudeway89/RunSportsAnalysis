# Forecast scorecard (auto, 2026-12-18 16:25 UTC)

Grades the **3,389 decided legs** we put on tickets (`legs.jsonl`). 1,207 more were left out because their stored price and house probability disagree (post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1581 | 0.4842 |
| Raw price (1/odds, margin left in) | 0.1555 | 0.4763 |
| Always the average win rate (78.3%) | 0.1700 | |

**Our own logged forecasts** (46 decided): Brier 0.1672 against the house's 0.1669 on the same legs; skill score -0.001 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,745 | 61 | 86.6% | 82.6% | +4.1pp ± 2.2 | +3.1pp | +3.8pp | +5.6pp / +1.7pp | +1.0% ± 2.6 | LEAD |
| 1.30-1.59 | 1,106 | 60 | 75.0% | 68.0% | +6.9pp ± 3.2 | +3.4pp | +6.4pp | +8.3pp / +5.2pp | +5.3% ± 4.6 | LEAD |
| 1.60-2.19 | 410 | 56 | 63.2% | 52.6% | +10.5pp ± 5.2 | +3.5pp | +9.6pp | +13.0pp / +7.2pp | +12.0% ± 9.4 | LEAD |
| 2.20-3.99 | 123 | 46 | 41.5% | 34.4% | +7.1pp ± 8.2 | +3.4pp | +5.3pp | +4.2pp / +16.8pp | +8.2% ± 21.8 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | +1.0pp | +0.9 | 11,789 / 1,745 | collecting (8 legs) | 2 | 8.0% | 0.5% |
| 1.30-1.59 | +3.5pp | +2.2 | 1,258 / 1,106 | collecting (12 legs) | 2 | 11.3% | 0.5% |
| 1.60-2.19 | +7.0pp | +2.7 | 304 / 410 | collecting (2 legs) | 2 | 14.6% | 0.5% |
| 2.20-3.99 | +3.7pp | +0.9 | 942 / 123 | collecting (0 legs) | 2 | 4.8% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 61 | 1.52× | 1.28× | 1.82× | 3.3% | 6.0% | 0.0% |
| singles, flat 1% on every leg under 2.20 | 61 | 1.60× | 1.31× | 1.95× | 4.0% | 7.6% | 0.0% |
| the tickets as played, 1% each | 59 | 0.02× | 0.01× | 0.04× | 97.8% | 98.6% | 100.0% |

The last row is what really happened: 448 settled tickets, 28 won, return -81% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 20-30% | 40 | 26.1% | 27.5% | 29.5% | +1.4pp ± 13.3 |
| 30-40% | 64 | 36.3% | 42.2% | 42.6% | +5.9pp ± 12.5 |
| 40-50% | 144 | 45.8% | 54.9% | 54.7% | +9.1pp ± 11.7 |
| 50-60% | 315 | 55.4% | 67.6% | 67.4% | +12.2pp ± 6.3 |
| 60-70% | 651 | 65.6% | 73.7% | 73.6% | +8.1pp ± 4.1 |
| 70-80% | 1,292 | 75.3% | 78.4% | 78.3% | +3.1pp ± 2.7 |
| 80-90% | 541 | 83.7% | 91.1% | 90.8% | +7.5pp ± 3.6 |
| 90-100% | 341 | 95.2% | 98.5% | 98.0% | +3.3pp ± 1.1 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

