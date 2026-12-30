# Forecast scorecard (auto, 2026-12-30 02:38 UTC)

Grades the **3,194 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1977 | 0.5825 |
| Raw price (1/odds, margin left in) | 0.1985 | 0.5846 |
| Always the average win rate (71.2%) | 0.2051 | |

**Our own logged forecasts** (471 decided): Brier 0.2041 against the house's 0.2041 on the same legs; skill score +0.000 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,342 | 58 | 79.0% | 77.9% | +1.1pp ± 2.1 | +3.2pp | +1.0pp | +0.9pp / +1.2pp | -2.7% ± 2.7 | LOSING |
| 1.30-1.59 | 1,510 | 61 | 68.1% | 68.4% | -0.2pp ± 2.1 | +3.2pp | -0.2pp | -1.9pp / +2.2pp | -4.7% ± 3.0 | LOSING |
| 1.60-2.19 | 319 | 41 | 55.8% | 53.4% | +2.4pp ± 5.6 | +3.2pp | +2.2pp | +10.5pp / -3.0pp | -1.6% ± 9.7 | NOT SHOWN |
| 2.20-3.99 | 20 | 7 | 25.0% | 39.0% | -14.0pp ± 12.7 | +2.2pp | -4.7pp | -31.9pp / -10.9pp | -41.6% ± 30.1 | LOSING |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.2pp | -2.0 | never at this edge / 1,342 | +0.13pp (t +0.6, 50 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.4pp | -3.2 | never at this edge / 1,510 | +0.87pp (t +2.0, 96 legs) | 1 | 0.0% | none |
| 1.60-2.19 | -0.7pp | -0.3 | never at this edge / 319 | +0.04pp (t +0.1, 34 legs) | 1 | 0.0% | none |
| 2.20-3.99 | -16.2pp | -2.5 | never at this edge / 20 | collecting (4 legs) | 1 | 0.0% | none |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles, flat 1% on every leg under 2.20 | 62 | 0.79× | 0.63× | 0.96× | 24.0% | 38.4% | 97.7% |
| the tickets as played, 1% each | 72 | 0.01× | 0.01× | 0.03× | 98.8% | 99.4% | 100.0% |

The last row is what really happened: 550 settled tickets, 38 won, return -77% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 84 | 46.4% | 44.0% | 44.3% | -2.4pp ± 10.0 |
| 50-60% | 272 | 55.5% | 60.7% | 60.5% | +5.2pp ± 6.3 |
| 60-70% | 885 | 66.0% | 66.6% | 66.5% | +0.5pp ± 3.1 |
| 70-80% | 1,624 | 75.0% | 74.2% | 74.1% | -0.8pp ± 2.1 |
| 80-90% | 309 | 81.8% | 86.4% | 85.9% | +4.6pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

