# What the engine has learned (auto, 2026-12-01 00:08 UTC)

Rebuilt every night by `engine/learn.py` from **5,049,824 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-01). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (15 of 1285 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,663 | -0.6pp | -4.7 | -0.6pp / -0.6pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,342 | +1.6pp | +4.6 | +1.7pp / +1.6pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,418 | +1.8pp | +4.4 | +1.2pp / +2.5pp | -1.3% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,100 | -3.9pp | -4.1 | -3.4pp / -4.5pp | -44.0% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,645 | +2.4pp | +3.8 | +2.5pp / +2.3pp | -4.0% | +1.7pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,362 | +2.4pp | +3.7 | +2.9pp / +2.1pp | -4.5% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,094 | -1.5pp | -3.6 | -0.9pp / -2.2pp | -34.3% | -1.2pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,038 | -3.8pp | -3.5 | -2.9pp / -4.7pp | -10.2% | -2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,469 | -0.8pp | -3.4 | -0.5pp / -1.2pp | -40.5% | -0.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,415 | +3.3pp | +3.4 | +2.9pp / +3.8pp | -0.7% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 737 | +6.0pp | +3.3 | +4.6pp / +7.4pp | +3.5% | +2.0pp |
| football | GG/NG | Yes | 2.20-3.99 | 753 | +5.9pp | +3.2 | +4.3pp / +7.4pp | +2.8% | +2.0pp |
| football | GG/NG | No | 1.30-1.59 | 950 | -5.0pp | -3.1 | -2.3pp / -7.5pp | -14.8% | -1.9pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,650 | -0.4pp | -3.0 | -0.3pp / -0.6pp | -28.2% | -0.3pp |
| football | GG/NG | No | 2.20-3.99 | 3,128 | +2.6pp | +3.0 | +2.1pp / +3.2pp | -4.2% | +1.8pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 115,360 | 3,209 | +0.005 | 0.024 | +0.2 | 0.000 |
| basketball | 77,117 | 1,168 | +0.069 | 0.053 | +1.3 | 0.000 |
| ice hockey | 19,642 | 822 | +0.040 | 0.093 | +0.4 | 0.000 |
| american football | 3,477 | 160 | -0.078 | 0.186 | -0.4 | 0.000 |
| rugby | 2,029 | 50 | -0.095 | 0.154 | -0.6 | 0.000 |
| volleyball | 628 | 339 | -0.124 | 0.170 | -0.7 | 0.000 |
| cricket | 178 | 90 | +0.190 | 0.409 | +0.5 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 29,341 | 4,868 | +0.8pp | +1.3 | -7.2% |
| all sports | form 15pp+ below price | 27,664 | 4,737 | -1.0pp | -1.5 | -8.6% |
| all sports | form 5-15pp above | 48,193 | 5,445 | +0.3pp | +0.7 | -7.3% |
| all sports | form 5-15pp below | 47,788 | 5,466 | -0.1pp | -0.2 | -7.7% |
| all sports | form within 5pp | 65,599 | 5,239 | -0.0pp | -0.3 | -7.5% |
| american football | form 15pp+ above price | 446 | 121 | +0.3pp | +0.1 | -6.6% |
| american football | form 15pp+ below price | 449 | 122 | -0.7pp | -0.1 | -7.9% |
| american football | form 5-15pp above | 737 | 153 | -2.7pp | -0.9 | -12.3% |
| american football | form 5-15pp below | 742 | 153 | +2.8pp | +0.9 | -1.8% |
| american football | form within 5pp | 1,103 | 142 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 10,128 | 1,043 | +1.5pp | +1.1 | -4.7% |
| basketball | form 15pp+ below price | 10,341 | 1,047 | -1.5pp | -1.1 | -10.1% |
| basketball | form 5-15pp above | 16,951 | 1,145 | +1.2pp | +1.2 | -5.1% |
| basketball | form 5-15pp below | 16,976 | 1,144 | -1.2pp | -1.3 | -9.6% |
| basketball | form within 5pp | 22,721 | 1,086 | -0.0pp | -0.4 | -7.0% |
| cricket | form 5-15pp above | 33 | 33 | +0.5pp | +0.1 | -12.1% |
| cricket | form 5-15pp below | 42 | 42 | -2.7pp | -0.4 | -13.5% |
| cricket | form within 5pp | 61 | 35 | -0.6pp | -0.2 | -8.8% |
| football | form 15pp+ above price | 16,538 | 2,997 | +0.5pp | +0.7 | -8.9% |
| football | form 15pp+ below price | 14,708 | 2,827 | -0.7pp | -1.0 | -8.0% |
| football | form 5-15pp above | 25,182 | 3,133 | -0.1pp | -0.2 | -8.6% |
| football | form 5-15pp below | 24,846 | 3,136 | +0.5pp | +1.0 | -6.8% |
| football | form within 5pp | 34,086 | 3,065 | +0.0pp | +0.1 | -7.9% |
| ice hockey | form 15pp+ above price | 1,543 | 547 | +1.8pp | +0.8 | -3.4% |
| ice hockey | form 15pp+ below price | 1,610 | 554 | -1.9pp | -0.9 | -8.9% |
| ice hockey | form 5-15pp above | 4,775 | 788 | -0.3pp | -0.2 | -7.4% |
| ice hockey | form 5-15pp below | 4,696 | 789 | +0.5pp | +0.5 | -5.5% |
| ice hockey | form within 5pp | 7,018 | 751 | -0.1pp | -0.8 | -7.5% |
| rugby | form 15pp+ above price | 572 | 50 | -2.8pp | -0.6 | -11.0% |
| rugby | form 15pp+ below price | 412 | 48 | +4.9pp | +0.7 | +5.3% |
| rugby | form 5-15pp above | 357 | 44 | +0.8pp | +0.2 | -5.6% |
| rugby | form 5-15pp below | 319 | 44 | -2.7pp | -0.6 | -14.3% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 73 | 73 | -1.3pp | -0.2 | -14.9% |
| volleyball | form 15pp+ below price | 100 | 100 | +3.6pp | +0.9 | -0.1% |
| volleyball | form 5-15pp above | 123 | 123 | +1.5pp | +0.4 | -8.9% |
| volleyball | form 5-15pp below | 133 | 133 | -0.2pp | -0.0 | -6.8% |
| volleyball | form within 5pp | 199 | 104 | -0.0pp | -0.1 | -5.3% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,178 | 470 | +0.2pp | +0.5 | -6.7% |
| researched, not vetoed: same markets | 102,059 | 5,255 | -0.1pp | -0.7 | -6.3% |
| research picks | 2,262 | 1,864 | -0.0pp | -0.0 | -4.3% |
