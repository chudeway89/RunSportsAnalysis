# Forecast scorecard (auto, 2026-12-25 02:07 UTC)

Grades the **2,973 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1954 | 0.5776 |
| Raw price (1/odds, margin left in) | 0.1961 | 0.5791 |
| Always the average win rate (72.1%) | 0.2011 | |

**Our own logged forecasts** (250 decided): Brier 0.1831 against the house's 0.1833 on the same legs; skill score +0.001 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,282 | 54 | 79.2% | 78.0% | +1.2pp ± 2.1 | +3.2pp | +1.1pp | +0.9pp / +1.4pp | -2.5% ± 2.7 | NOT SHOWN |
| 1.30-1.59 | 1,428 | 56 | 68.3% | 68.4% | -0.0pp ± 2.0 | +3.2pp | -0.0pp | -2.1pp / +2.6pp | -4.4% ± 2.9 | LOSING |
| 1.60-2.19 | 254 | 36 | 59.1% | 53.3% | +5.7pp ± 5.2 | +3.4pp | +4.9pp | +8.6pp / +3.7pp | +3.7% ± 9.5 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.0pp | -1.9 | never at this edge / 1,282 | +0.24pp (t +0.8, 25 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.3pp | -3.2 | never at this edge / 1,428 | +0.82pp (t +1.6, 73 legs) | 1 | 0.0% | none |
| 1.60-2.19 | +2.3pp | +0.9 | 2,448 / 254 | collecting (7 legs) | 2 | 4.2% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 36 | 1.05× | 0.95× | 1.15× | 4.2% | 9.0% | 21.6% |
| singles, flat 1% on every leg under 2.20 | 57 | 0.85× | 0.70× | 1.02× | 19.0% | 31.7% | 92.7% |
| the tickets as played, 1% each | 67 | 0.02× | 0.01× | 0.04× | 98.3% | 99.1% | 100.0% |

The last row is what really happened: 515 settled tickets, 36 won, return -76% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 59 | 47.2% | 47.5% | 47.6% | +0.2pp ± 13.3 |
| 50-60% | 220 | 55.5% | 64.5% | 64.3% | +9.0pp ± 5.9 |
| 60-70% | 835 | 66.1% | 66.8% | 66.7% | +0.8pp ± 3.2 |
| 70-80% | 1,535 | 75.0% | 74.3% | 74.2% | -0.7pp ± 2.1 |
| 80-90% | 307 | 81.8% | 86.6% | 86.2% | +4.8pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

