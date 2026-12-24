# Forecast scorecard (auto, 2026-12-24 21:09 UTC)

Grades the **2,962 decided legs** we put on tickets (`legs.jsonl`). 2,103 more have no independent pre-kick-off price (no tape that day, or a market the tape does not hold) and are left out; they won 69% on the ledger. Prices come from the forecast log or the market tape, never from the ledger (see the note in `scorecard.py`: the old filter removed losers and showed a +6pp edge that was not there). (post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1952 | 0.5770 |
| Raw price (1/odds, margin left in) | 0.1957 | 0.5783 |
| Always the average win rate (72.2%) | 0.2005 | |

**Our own logged forecasts** (243 decided): Brier 0.1811 against the house's 0.1813 on the same legs; skill score +0.001 (above 0 means we beat the house probability).

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,280 | 54 | 79.2% | 78.0% | +1.2pp ± 2.1 | +3.2pp | +1.1pp | +0.9pp / +1.5pp | -2.5% ± 2.7 | NOT SHOWN |
| 1.30-1.59 | 1,424 | 56 | 68.4% | 68.4% | +0.0pp ± 2.0 | +3.2pp | +0.0pp | -2.1pp / +2.7pp | -4.4% ± 2.9 | LOSING |
| 1.60-2.19 | 249 | 36 | 59.8% | 53.4% | +6.5pp ± 5.0 | +3.4pp | +5.6pp | +8.6pp / +4.9pp | +5.1% ± 9.1 | LEAD |

PROVEN: edge beats the margin by the raised bar (section 3) and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Is it proven, and how should it be staked?

The test is the average of (result − price paid), never the win rate. The bar on t is **3.0**, not 2: we have tested many rules over six months, and the more ideas you test, the better the best one looks by luck. "Legs needed" is the sample that would prove an edge of this size, allowing for legs of one day moving together.

| Odds | Result − price | t | Legs needed / have | Closing line value | Evidence level (1–4) | Full Kelly | Stake per single |
|---|---|---|---|---|---|---|---|
| <1.30 | -2.0pp | -1.8 | never at this edge / 1,280 | +0.17pp (t +0.5, 23 legs) | 1 | 0.0% | none |
| 1.30-1.59 | -3.2pp | -3.1 | never at this edge / 1,424 | +0.81pp (t +1.6, 72 legs) | 1 | 0.0% | none |
| 1.60-2.19 | +3.0pp | +1.2 | 1,387 / 249 | collecting (4 legs) | 2 | 5.7% | 0.5% |

Evidence levels, weakest first: 1 win rate only · 2 profit · 3 result − price with t at the bar · 4 the same, holding in the later half, with prices moving our way before kick-off. Stake per single: PROVEN = 0.25 × Kelly at the shrunk edge, at most 2.0%; LEAD = at most 0.5%; otherwise none. At most 15.0% of the bankroll on one day. Do not raise stakes below level 3.

## 4. What to expect (the record replayed 2,000 times, days drawn at random)

| Staking | Days | Median bankroll | Worst 1 in 20 | Best 1 in 20 | Typical worst drawdown | Drawdown 1 in 20 | Runs ending down |
|---|---|---|---|---|---|---|---|
| singles at the stakes in section 3 | 36 | 1.07× | 0.98× | 1.17× | 3.6% | 7.7% | 11.6% |
| singles, flat 1% on every leg under 2.20 | 57 | 0.87× | 0.72× | 1.03× | 17.3% | 29.4% | 90.8% |
| the tickets as played, 1% each | 67 | 0.02× | 0.01× | 0.04× | 98.3% | 99.1% | 100.0% |

The last row is what really happened: 513 settled tickets, 36 won, return -76% per unit staked. The first two rows are the same legs, had each been staked alone.

This assumes the future looks like the record. It does not warn of a change of regime, and the edge has been shrinking month by month.

## 5. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 40-50% | 58 | 47.3% | 48.3% | 48.4% | +1.0pp ± 13.3 |
| 50-60% | 216 | 55.5% | 65.3% | 65.0% | +9.7pp ± 6.0 |
| 60-70% | 833 | 66.1% | 66.9% | 66.8% | +0.8pp ± 3.2 |
| 70-80% | 1,532 | 75.0% | 74.3% | 74.3% | -0.7pp ± 2.1 |
| 80-90% | 306 | 81.8% | 86.6% | 86.1% | +4.8pp ± 3.8 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

