# Forecast scorecard (auto, 2026-12-26 02:15 UTC)

Grades the **2,978 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1954 | 0.5776 |
| Raw price (1/odds, margin left in) | 0.1961 | 0.5791 |
| Always the average win rate (72.1%) | 0.2012 | |

**Our own logged forecasts** (255 decided): Brier 0.1835 against the house's 0.1836 on the same legs; skill score +0.001 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,283 | 54 | 79.2% | 78.0% | +1.2pp ± 2.1 | +3.2pp | +1.1pp | +0.9pp / +1.5pp | -2.5% ± 2.7 | NOT SHOWN |
| 1.30-1.59 | 1,429 | 57 | 68.4% | 68.4% | -0.0pp ± 2.0 | +3.2pp | -0.0pp | -2.1pp / +3.2pp | -4.4% ± 2.9 | LOSING |
| 1.60-2.19 | 257 | 37 | 58.8% | 53.3% | +5.5pp ± 5.2 | +3.4pp | +4.7pp | +9.1pp / +2.4pp | +3.3% ± 9.4 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.0pp | -1.9 | never at this edge / 1,283 | +0.14pp (t +0.5, 26 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.2pp | -3.2 | never at this edge / 1,429 | +0.82pp (t +1.6, 73 legs) | 1 | 0.0% | none |
| 1.60-2.19 | +2.0pp | +0.8 | 3,122 / 257 | collecting (10 legs) | 2 | 3.7% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 37 | 1.04× | 0.95× | 1.15× | 4.3% | 9.4% | 22.8% |
| singles, flat 1% on every leg under 2.20 | 58 | 0.85× | 0.70× | 1.01× | 18.8% | 31.6% | 94.0% |
| the tickets as played, 1% each | 68 | 0.02× | 0.01× | 0.03× | 98.3% | 99.1% | 100.0% |

The last row is what really happened: 516 settled tickets, 36 won, return -76% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 60 | 47.2% | 48.3% | 48.4% | +1.1pp ± 12.8 |
| 50-60% | 222 | 55.5% | 64.0% | 63.7% | +8.5pp ± 6.0 |
| 60-70% | 836 | 66.1% | 66.9% | 66.8% | +0.8pp ± 3.2 |
| 70-80% | 1,536 | 75.0% | 74.3% | 74.2% | -0.7pp ± 2.1 |
| 80-90% | 307 | 81.8% | 86.6% | 86.2% | +4.8pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

