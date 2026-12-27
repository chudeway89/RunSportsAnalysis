# Forecast scorecard (auto, 2026-12-27 17:40 UTC)

Grades the **3,087 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1962 | 0.5792 |
| Raw price (1/odds, margin left in) | 0.1968 | 0.5808 |
| Always the average win rate (71.7%) | 0.2030 | |

**Our own logged forecasts** (364 decided): Brier 0.1934 against the house's 0.1934 on the same legs; skill score +0.000 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,314 | 56 | 79.1% | 78.0% | +1.2pp ± 2.1 | +3.2pp | +1.1pp | +1.0pp / +1.3pp | -2.6% ± 2.6 | NOT SHOWN |
| 1.30-1.59 | 1,467 | 59 | 68.4% | 68.4% | +0.1pp ± 2.0 | +3.2pp | +0.0pp | -2.1pp / +3.3pp | -4.3% ± 2.9 | LOSING |
| 1.60-2.19 | 291 | 39 | 56.4% | 53.3% | +3.0pp ± 6.0 | +3.3pp | +2.7pp | +10.0pp / -2.3pp | -0.7% ± 10.4 | NOT SHOWN |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.0pp | -1.9 | never at this edge / 1,314 | +0.06pp (t +0.3, 36 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.2pp | -3.1 | never at this edge / 1,467 | +0.98pp (t +2.0, 85 legs) | 1 | 0.0% | none |
| 1.60-2.19 | -0.2pp | -0.1 | never at this edge / 291 | -0.19pp (t -0.3, 23 legs) | 1 | 0.0% | none |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles, flat 1% on every leg under 2.20 | 60 | 0.83× | 0.68× | 0.99× | 20.9% | 34.2% | 95.4% |
| the tickets as played, 1% each | 70 | 0.01× | 0.01× | 0.03× | 98.6% | 99.3% | 100.0% |

The last row is what really happened: 536 settled tickets, 37 won, return -76% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 74 | 46.8% | 45.9% | 46.2% | -0.9pp ± 10.7 |
| 50-60% | 247 | 55.5% | 61.5% | 61.4% | +6.1pp ± 6.4 |
| 60-70% | 859 | 66.1% | 66.8% | 66.7% | +0.8pp ± 3.1 |
| 70-80% | 1,582 | 75.0% | 74.4% | 74.3% | -0.6pp ± 2.1 |
| 80-90% | 307 | 81.8% | 86.6% | 86.2% | +4.8pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

