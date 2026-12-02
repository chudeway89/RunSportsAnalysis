# What the engine has learned (auto, 2026-12-02 17:19 UTC)

Rebuilt every night by `engine/learn.py` from **5,149,275 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-02). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (16 of 1298 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,790 | -0.6pp | -4.7 | -0.6pp / -0.6pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,468 | +1.6pp | +4.5 | +1.7pp / +1.4pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,536 | +1.8pp | +4.4 | +1.4pp / +2.3pp | -1.3% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,127 | -3.8pp | -4.0 | -3.6pp / -4.1pp | -43.3% | -1.6pp |
| football | Winning Margin | other | 2.20-3.99 | 3,719 | +2.3pp | +3.7 | +2.6pp / +2.1pp | -4.3% | +1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,207 | -1.5pp | -3.7 | -1.0pp / -2.1pp | -34.4% | -1.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,431 | +2.4pp | +3.7 | +3.0pp / +2.0pp | -4.5% | +1.8pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,077 | -3.9pp | -3.7 | -2.9pp / -5.0pp | -10.4% | -2.3pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,459 | +3.4pp | +3.5 | +3.0pp / +3.9pp | -0.4% | +2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,586 | -0.8pp | -3.5 | -0.5pp / -1.2pp | -40.6% | -0.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 770 | +6.1pp | +3.4 | +4.6pp / +7.5pp | +3.3% | +2.1pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 751 | +6.1pp | +3.4 | +4.9pp / +7.3pp | +3.8% | +2.0pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,777 | -0.4pp | -3.2 | -0.2pp / -0.6pp | -28.4% | -0.3pp |
| football | GG/NG | No | 1.30-1.59 | 974 | -4.9pp | -3.1 | -2.5pp / -7.2pp | -14.7% | -1.9pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,280 | +2.3pp | +3.0 | +2.4pp / +2.3pp | -5.0% | +1.7pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,620 | +1.6pp | +3.0 | +0.4pp / +2.8pp | -8.9% | +1.3pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 124,122 | 3,449 | -0.007 | 0.023 | -0.3 | 0.000 |
| basketball | 83,449 | 1,270 | +0.082 | 0.051 | +1.6 | 0.000 |
| ice hockey | 21,557 | 899 | +0.028 | 0.089 | +0.3 | 0.000 |
| american football | 3,503 | 161 | -0.052 | 0.186 | -0.3 | 0.000 |
| rugby | 2,029 | 50 | -0.095 | 0.154 | -0.6 | 0.000 |
| volleyball | 672 | 364 | -0.076 | 0.167 | -0.5 | 0.000 |
| cricket | 193 | 98 | +0.353 | 0.413 | +0.8 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 31,888 | 5,237 | +0.7pp | +1.2 | -7.4% |
| all sports | form 15pp+ below price | 30,124 | 5,106 | -0.8pp | -1.3 | -8.3% |
| all sports | form 5-15pp above | 51,868 | 5,863 | +0.5pp | +1.3 | -6.8% |
| all sports | form 5-15pp below | 51,398 | 5,888 | -0.3pp | -0.8 | -8.1% |
| all sports | form within 5pp | 70,401 | 5,637 | +0.0pp | +0.2 | -7.4% |
| american football | form 15pp+ above price | 449 | 122 | +0.7pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 452 | 123 | -1.1pp | -0.2 | -8.5% |
| american football | form 5-15pp above | 743 | 154 | -2.2pp | -0.7 | -11.5% |
| american football | form 5-15pp below | 748 | 154 | +2.4pp | +0.8 | -2.6% |
| american football | form within 5pp | 1,111 | 143 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 10,981 | 1,132 | +1.7pp | +1.3 | -4.5% |
| basketball | form 15pp+ below price | 11,208 | 1,136 | -1.7pp | -1.3 | -10.5% |
| basketball | form 5-15pp above | 18,341 | 1,245 | +1.8pp | +2.0 | -3.7% |
| basketball | form 5-15pp below | 18,356 | 1,244 | -1.9pp | -2.0 | -10.9% |
| basketball | form within 5pp | 24,563 | 1,181 | -0.1pp | -0.9 | -6.9% |
| cricket | form 5-15pp above | 34 | 34 | +1.8pp | +0.2 | -9.4% |
| cricket | form 5-15pp below | 43 | 43 | -3.8pp | -0.5 | -15.5% |
| cricket | form within 5pp | 72 | 41 | -0.2pp | -0.1 | -7.8% |
| football | form 15pp+ above price | 18,077 | 3,223 | +0.2pp | +0.3 | -9.3% |
| football | form 15pp+ below price | 16,132 | 3,046 | -0.4pp | -0.6 | -7.4% |
| football | form 5-15pp above | 26,969 | 3,363 | -0.2pp | -0.4 | -8.7% |
| football | form 5-15pp below | 26,586 | 3,368 | +0.5pp | +1.2 | -6.7% |
| football | form within 5pp | 36,358 | 3,285 | +0.1pp | +0.8 | -7.7% |
| ice hockey | form 15pp+ above price | 1,692 | 597 | +0.8pp | +0.4 | -5.4% |
| ice hockey | form 15pp+ below price | 1,769 | 607 | -0.9pp | -0.4 | -6.8% |
| ice hockey | form 5-15pp above | 5,254 | 862 | +0.0pp | +0.0 | -6.9% |
| ice hockey | form 5-15pp below | 5,165 | 863 | +0.2pp | +0.2 | -6.2% |
| ice hockey | form within 5pp | 7,677 | 822 | -0.0pp | -0.2 | -7.2% |
| rugby | form 15pp+ above price | 572 | 50 | -2.8pp | -0.6 | -11.0% |
| rugby | form 15pp+ below price | 412 | 48 | +4.9pp | +0.7 | +5.3% |
| rugby | form 5-15pp above | 357 | 44 | +0.8pp | +0.2 | -5.6% |
| rugby | form 5-15pp below | 319 | 44 | -2.7pp | -0.6 | -14.3% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 75 | 75 | -0.8pp | -0.2 | -13.4% |
| volleyball | form 15pp+ below price | 106 | 106 | +2.8pp | +0.7 | -1.2% |
| volleyball | form 5-15pp above | 135 | 135 | +2.3pp | +0.6 | -5.5% |
| volleyball | form 5-15pp below | 147 | 147 | -0.7pp | -0.2 | -7.4% |
| volleyball | form within 5pp | 209 | 109 | -0.0pp | -0.1 | -5.5% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,435 | 487 | +0.2pp | +0.5 | -6.7% |
| researched, not vetoed: same markets | 108,414 | 5,576 | -0.1pp | -0.8 | -6.4% |
| research picks | 2,364 | 1,955 | +0.0pp | +0.1 | -4.2% |
