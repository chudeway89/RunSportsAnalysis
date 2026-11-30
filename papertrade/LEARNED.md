# What the engine has learned (auto, 2026-11-30 03:10 UTC)

Rebuilt every night by `engine/learn.py` from **5,014,876 settled outcomes** on every market of every fixture (2026-10-12 to 2026-11-30). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (17 of 1281 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,613 | -0.6pp | -4.6 | -0.6pp / -0.6pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,296 | +1.6pp | +4.4 | +1.7pp / +1.5pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,374 | +1.8pp | +4.3 | +1.2pp / +2.5pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,097 | -3.9pp | -4.0 | -3.4pp / -4.4pp | -43.9% | -1.6pp |
| football | Winning Margin | other | 2.20-3.99 | 3,607 | +2.5pp | +4.0 | +2.5pp / +2.5pp | -3.5% | +1.8pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,328 | +2.5pp | +3.8 | +2.9pp / +2.3pp | -4.1% | +1.9pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,050 | -1.5pp | -3.6 | -0.9pp / -2.2pp | -34.2% | -1.2pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,028 | -3.8pp | -3.5 | -2.9pp / -4.8pp | -10.2% | -2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,425 | -0.8pp | -3.3 | -0.5pp / -1.2pp | -40.4% | -0.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,400 | +3.3pp | +3.3 | +2.9pp / +3.7pp | -0.8% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 731 | +6.1pp | +3.3 | +4.6pp / +7.6pp | +3.7% | +2.0pp |
| football | GG/NG | Yes | 2.20-3.99 | 746 | +6.0pp | +3.3 | +4.3pp / +7.7pp | +3.1% | +2.0pp |
| football | GG/NG | No | 2.20-3.99 | 3,114 | +2.7pp | +3.1 | +2.1pp / +3.3pp | -4.0% | +1.8pp |
| football | 1st Half - Handicap | Home level | 4.00+ | 6,849 | -0.9pp | -3.1 | -0.2pp / -1.6pp | -28.2% | -0.8pp |
| football | GG/NG | No | 1.30-1.59 | 940 | -4.9pp | -3.0 | -2.3pp / -7.5pp | -14.7% | -1.9pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,600 | -0.4pp | -3.0 | -0.3pp / -0.6pp | -28.2% | -0.3pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,491 | +1.6pp | +3.0 | +0.5pp / +2.7pp | -8.7% | +1.3pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 112,390 | 3,125 | +0.009 | 0.024 | +0.4 | 0.000 |
| basketball | 76,134 | 1,156 | +0.053 | 0.052 | +1.0 | 0.000 |
| ice hockey | 19,093 | 800 | +0.041 | 0.095 | +0.4 | 0.000 |
| american football | 3,447 | 159 | -0.074 | 0.192 | -0.4 | 0.000 |
| rugby | 2,029 | 50 | -0.095 | 0.154 | -0.6 | 0.000 |
| volleyball | 613 | 331 | -0.151 | 0.172 | -0.9 | 0.000 |
| cricket | 161 | 81 | -0.146 | 0.413 | -0.3 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 28,715 | 4,760 | +0.7pp | +1.1 | -7.5% |
| all sports | form 15pp+ below price | 27,056 | 4,629 | -0.9pp | -1.3 | -8.4% |
| all sports | form 5-15pp above | 47,178 | 5,323 | +0.3pp | +0.7 | -7.3% |
| all sports | form 5-15pp below | 46,739 | 5,340 | -0.1pp | -0.2 | -7.7% |
| all sports | form within 5pp | 64,333 | 5,122 | -0.0pp | -0.5 | -7.6% |
| american football | form 15pp+ above price | 433 | 120 | +0.5pp | +0.1 | -6.4% |
| american football | form 15pp+ below price | 436 | 121 | -0.8pp | -0.2 | -8.3% |
| american football | form 5-15pp above | 735 | 152 | -2.7pp | -0.9 | -12.5% |
| american football | form 5-15pp below | 740 | 152 | +2.8pp | +0.9 | -1.8% |
| american football | form within 5pp | 1,103 | 142 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 9,993 | 1,032 | +1.1pp | +0.8 | -5.8% |
| basketball | form 15pp+ below price | 10,199 | 1,036 | -1.1pp | -0.8 | -9.3% |
| basketball | form 5-15pp above | 16,740 | 1,133 | +1.0pp | +1.1 | -5.5% |
| basketball | form 5-15pp below | 16,748 | 1,132 | -1.0pp | -1.1 | -9.3% |
| basketball | form within 5pp | 22,454 | 1,074 | -0.0pp | -0.6 | -7.0% |
| cricket | form 5-15pp above | 32 | 32 | -1.1pp | -0.1 | -15.4% |
| cricket | form 5-15pp below | 38 | 38 | -2.1pp | -0.3 | -14.1% |
| cricket | form within 5pp | 53 | 30 | +1.2pp | +0.5 | -5.6% |
| football | form 15pp+ above price | 16,104 | 2,918 | +0.5pp | +0.8 | -8.8% |
| football | form 15pp+ below price | 14,303 | 2,749 | -0.9pp | -1.1 | -8.2% |
| football | form 5-15pp above | 24,517 | 3,053 | +0.0pp | +0.1 | -8.3% |
| football | form 5-15pp below | 24,164 | 3,054 | +0.3pp | +0.8 | -7.1% |
| football | form within 5pp | 33,302 | 2,987 | +0.0pp | +0.1 | -7.9% |
| ice hockey | form 15pp+ above price | 1,502 | 533 | +1.8pp | +0.8 | -3.4% |
| ice hockey | form 15pp+ below price | 1,566 | 540 | -1.9pp | -0.9 | -9.2% |
| ice hockey | form 5-15pp above | 4,645 | 766 | -0.2pp | -0.2 | -7.3% |
| ice hockey | form 5-15pp below | 4,568 | 767 | +0.5pp | +0.4 | -5.6% |
| ice hockey | form within 5pp | 6,812 | 730 | -0.1pp | -1.1 | -7.6% |
| rugby | form 15pp+ above price | 572 | 50 | -2.8pp | -0.6 | -11.0% |
| rugby | form 15pp+ below price | 412 | 48 | +4.9pp | +0.7 | +5.3% |
| rugby | form 5-15pp above | 357 | 44 | +0.8pp | +0.2 | -5.6% |
| rugby | form 5-15pp below | 319 | 44 | -2.7pp | -0.6 | -14.3% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 72 | 72 | -1.0pp | -0.2 | -13.7% |
| volleyball | form 15pp+ below price | 98 | 98 | +3.2pp | +0.8 | -0.6% |
| volleyball | form 5-15pp above | 117 | 117 | -1.0pp | -0.2 | -13.8% |
| volleyball | form 5-15pp below | 128 | 128 | +1.8pp | +0.4 | -3.1% |
| volleyball | form within 5pp | 198 | 103 | +0.2pp | +0.4 | -4.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,011 | 461 | +0.3pp | +0.7 | -6.6% |
| researched, not vetoed: same markets | 100,837 | 5,193 | -0.1pp | -0.6 | -6.3% |
| research picks | 2,218 | 1,830 | -0.1pp | -0.1 | -4.5% |
