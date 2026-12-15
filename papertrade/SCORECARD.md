# Forecast scorecard (auto, 2026-12-15 20:54 UTC)

Grades the **3,286 decided legs** we put on tickets (`legs.jsonl`). 1,150 more were left out because their stored price and house probability disagree (post-settlement or phantom prices). Errors are clustered by day: legs of one day win and lose together.

## 1. Forecast quality (lower is better)

| Forecast | Brier | Log loss |
|---|---|---|
| House probability | 0.1565 | 0.4802 |
| Raw price (1/odds, margin left in) | 0.1537 | 0.4718 |
| Always the average win rate (78.5%) | 0.1685 | |

**Our own forecasts:** 0 logged in `forecasts.jsonl`, none decided yet. Until they settle, only our *selection* is graded (section 2), not our probabilities.

## 2. Edge against cost, by odds band

A single pays only when the edge (win rate − house probability) is larger than the margin in the price ("needed"). "Shrunk" pulls the edge towards zero for small samples (prior worth 40 legs; a day counts for at most 8).

| Odds | Legs | Days | Win | House said | Edge ± 2SE | Needed | Shrunk edge | Early / late | Singles ROI ± 2SE | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| <1.30 | 1,703 | 59 | 87.2% | 82.7% | +4.5pp ± 2.2 | +3.1pp | +4.1pp | +5.6pp / +2.7pp | +1.6% ± 2.6 | LEAD |
| 1.30-1.59 | 1,049 | 58 | 74.9% | 68.0% | +7.0pp ± 3.4 | +3.4pp | +6.4pp | +8.4pp / +5.0pp | +5.3% ± 4.8 | PROVEN |
| 1.60-2.19 | 406 | 55 | 63.3% | 52.6% | +10.7pp ± 5.2 | +3.5pp | +9.7pp | +13.3pp / +7.3pp | +12.3% ± 9.4 | PROVEN |
| 2.20-3.99 | 123 | 46 | 41.5% | 34.4% | +7.1pp ± 8.2 | +3.4pp | +5.3pp | +3.4pp / +18.0pp | +8.2% ± 21.8 | LEAD |

PROVEN: edge beats the margin by 2 standard errors and in both halves. LEAD: beats it on average and is positive in both halves. NOT SHOWN: cannot tell from this sample. LOSING: below the margin by 2 standard errors.

## 3. Calibration of the house probability on the legs we chose

| House said | Legs | Said (mean) | Happened | Shrunk (Beta 2,2) | Gap ± 2SE |
|---|---|---|---|---|---|
| 20-30% | 40 | 26.1% | 27.5% | 29.5% | +1.4pp ± 13.3 |
| 30-40% | 64 | 36.3% | 42.2% | 42.6% | +5.9pp ± 12.5 |
| 40-50% | 144 | 45.8% | 54.9% | 54.7% | +9.1pp ± 11.7 |
| 50-60% | 311 | 55.4% | 67.8% | 67.6% | +12.4pp ± 6.3 |
| 60-70% | 622 | 65.6% | 73.6% | 73.5% | +8.0pp ± 4.3 |
| 70-80% | 1,228 | 75.4% | 79.0% | 78.9% | +3.6pp ± 2.7 |
| 80-90% | 535 | 83.7% | 91.2% | 90.9% | +7.5pp ± 3.6 |
| 90-100% | 341 | 95.2% | 98.5% | 98.0% | +3.3pp ± 1.1 |

A positive gap means the legs we chose won more often than the house probability said: that is selection, not a house error (on the whole board the house is calibrated, see LEARNED.md).

