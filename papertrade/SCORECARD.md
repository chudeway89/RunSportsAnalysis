# Forecast scorecard (auto, 2026-12-29 04:23 UTC)

Grades the **3,157 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1969 | 0.5808 |
| Raw price (1/odds, margin left in) | 0.1976 | 0.5827 |
| Always the average win rate (71.5%) | 0.2039 | |

**Our own logged forecasts** (434 decided): Brier 0.1990 against the house's 0.1990 on the same legs; skill score +0.000 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,333 | 57 | 78.9% | 78.0% | +1.0pp ± 2.2 | +3.2pp | +0.9pp | +1.0pp / +0.9pp | -2.8% ± 2.7 | LOSING |
| 1.30-1.59 | 1,492 | 60 | 68.6% | 68.4% | +0.2pp ± 2.0 | +3.2pp | +0.2pp | -2.1pp / +3.5pp | -4.1% ± 2.9 | LOSING |
| 1.60-2.19 | 311 | 40 | 56.3% | 53.4% | +2.9pp ± 5.7 | +3.2pp | +2.6pp | +10.0pp / -2.0pp | -0.7% ± 9.9 | NOT SHOWN |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.3pp | -2.1 | never at this edge / 1,333 | +0.27pp (t +1.3, 41 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.0pp | -3.0 | never at this edge / 1,492 | +0.95pp (t +2.1, 90 legs) | 1 | 0.0% | none |
| 1.60-2.19 | -0.3pp | -0.1 | never at this edge / 311 | -0.00pp (t -0.0, 33 legs) | 1 | 0.0% | none |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles, flat 1% on every leg under 2.20 | 61 | 0.83× | 0.68× | 1.00× | 20.6% | 33.9% | 95.2% |
| the tickets as played, 1% each | 71 | 0.01× | 0.01× | 0.03× | 98.6% | 99.3% | 100.0% |

The last row is what really happened: 541 settled tickets, 38 won, return -76% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 81 | 46.5% | 44.4% | 44.7% | -2.0pp ± 10.4 |
| 50-60% | 266 | 55.5% | 60.9% | 60.7% | +5.4pp ± 6.5 |
| 60-70% | 873 | 66.0% | 66.9% | 66.8% | +0.9pp ± 3.1 |
| 70-80% | 1,609 | 75.0% | 74.3% | 74.3% | -0.7pp ± 2.2 |
| 80-90% | 309 | 81.8% | 86.4% | 85.9% | +4.6pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

