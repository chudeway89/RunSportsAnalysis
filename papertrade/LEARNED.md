# What the engine has learned (auto, 2026-12-27 17:39 UTC)

Rebuilt every night by `engine/learn.py` from **5,515,346 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-27). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (21 of 1374 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,213 | -0.6pp | -4.7 | -0.7pp / -0.3pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,877 | +1.6pp | +4.5 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,945 | +1.7pp | +4.2 | +1.4pp / +2.4pp | -1.5% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,205 | -3.6pp | -3.8 | -4.9pp / -1.0pp | -41.9% | -1.6pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,220 | -3.9pp | -3.8 | -3.7pp / -4.2pp | -10.4% | -2.3pp |
| football | Winning Margin | other | 2.20-3.99 | 3,976 | +2.3pp | +3.7 | +2.4pp / +2.0pp | -4.6% | +1.6pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,629 | +3.5pp | +3.7 | +3.4pp / +3.6pp | -0.4% | +2.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,649 | +2.4pp | +3.7 | +2.7pp / +1.8pp | -4.6% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,593 | -1.5pp | -3.6 | -1.1pp / -2.2pp | -33.9% | -1.2pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,200 | -0.4pp | -3.4 | -0.4pp / -0.5pp | -28.3% | -0.4pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,219 | -3.5pp | -3.3 | -3.2pp / -3.9pp | -13.2% | -2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,003 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.1% | -0.6pp |
| football | 1X2 | Away | 1.60-2.19 | 2,037 | +3.5pp | +3.2 | +3.6pp / +3.4pp | +0.7% | +2.0pp |
| football | Away Team Total Corners | Under | 4.00+ | 967 | +4.2pp | +3.2 | +2.6pp / +7.4pp | +3.8% | +1.7pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,096 | -3.4pp | -3.1 | -3.3pp / -3.5pp | -14.1% | -2.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,107 | -1.3pp | -3.0 | -0.9pp / -2.2pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,107 | +1.3pp | +3.0 | +0.9pp / +2.2pp | -5.2% | +1.2pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 827 | +5.2pp | +3.0 | +5.3pp / +5.0pp | +1.8% | +1.8pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,030 | -3.3pp | -3.0 | -3.8pp / -2.5pp | -18.1% | -1.9pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,937 | +1.5pp | +3.0 | +1.1pp / +2.4pp | -9.2% | +1.2pp |
| football | Away Team Total Corners | Over | <1.30 | 1,670 | -3.1pp | -3.0 | -2.3pp / -4.5pp | -7.7% | -1.6pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 150,839 | 4,134 | -0.010 | 0.021 | -0.5 | 0.000 |
| basketball | 136,064 | 2,026 | +0.066 | 0.041 | +1.6 | 0.000 |
| ice hockey | 32,128 | 1,339 | +0.091 | 0.070 | +1.3 | 0.000 |
| american football | 4,185 | 185 | -0.062 | 0.171 | -0.4 | 0.000 |
| rugby | 2,777 | 65 | -0.029 | 0.136 | -0.2 | 0.000 |
| volleyball | 1,022 | 549 | -0.082 | 0.135 | -0.6 | 0.000 |
| cricket | 272 | 140 | +0.354 | 0.333 | +1.1 | 0.000 |
| baseball | 240 | 56 | -0.465 | 0.334 | -1.4 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 43,516 | 6,938 | +0.8pp | +1.5 | -6.9% |
| all sports | form 15pp+ below price | 41,481 | 6,800 | -1.0pp | -1.8 | -8.5% |
| all sports | form 5-15pp above | 72,069 | 7,833 | +0.2pp | +0.6 | -7.3% |
| all sports | form 5-15pp below | 71,518 | 7,869 | -0.1pp | -0.1 | -7.4% |
| all sports | form within 5pp | 98,943 | 7,526 | -0.0pp | -0.1 | -7.4% |
| american football | form 15pp+ above price | 563 | 141 | +0.8pp | +0.2 | -5.3% |
| american football | form 15pp+ below price | 568 | 142 | -1.2pp | -0.3 | -8.6% |
| american football | form 5-15pp above | 871 | 178 | -2.8pp | -1.0 | -12.7% |
| american football | form 5-15pp below | 876 | 178 | +3.0pp | +1.0 | -1.6% |
| american football | form within 5pp | 1,307 | 164 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 58 | 41 | -14.9pp | -2.3 | -34.6% |
| baseball | form 5-15pp below | 57 | 40 | +16.1pp | +2.5 | +23.5% |
| basketball | form 15pp+ above price | 17,333 | 1,782 | +1.8pp | +1.7 | -3.9% |
| basketball | form 15pp+ below price | 17,702 | 1,789 | -1.8pp | -1.7 | -10.3% |
| basketball | form 5-15pp above | 29,918 | 1,991 | +0.6pp | +0.8 | -6.1% |
| basketball | form 5-15pp below | 29,927 | 1,993 | -0.5pp | -0.8 | -8.0% |
| basketball | form within 5pp | 41,184 | 1,903 | -0.0pp | -0.9 | -7.0% |
| cricket | form 15pp+ below price | 36 | 36 | -0.3pp | -0.0 | -2.7% |
| cricket | form 5-15pp above | 48 | 48 | +5.5pp | +0.8 | +3.0% |
| cricket | form 5-15pp below | 59 | 59 | -5.8pp | -0.9 | -18.4% |
| cricket | form within 5pp | 101 | 57 | -0.5pp | -0.3 | -7.3% |
| football | form 15pp+ above price | 22,060 | 3,871 | -0.1pp | -0.1 | -9.7% |
| football | form 15pp+ below price | 19,705 | 3,669 | -0.2pp | -0.4 | -6.9% |
| football | form 5-15pp above | 32,744 | 4,035 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 32,335 | 4,042 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 43,995 | 3,940 | +0.0pp | +0.6 | -7.8% |
| ice hockey | form 15pp+ above price | 2,638 | 903 | +2.3pp | +1.4 | -2.2% |
| ice hockey | form 15pp+ below price | 2,733 | 910 | -2.4pp | -1.5 | -9.9% |
| ice hockey | form 5-15pp above | 7,704 | 1,275 | +0.5pp | +0.6 | -5.8% |
| ice hockey | form 5-15pp below | 7,579 | 1,277 | -0.4pp | -0.4 | -7.3% |
| ice hockey | form within 5pp | 11,474 | 1,222 | +0.0pp | +0.1 | -7.1% |
| rugby | form 15pp+ above price | 742 | 65 | -1.3pp | -0.3 | -9.5% |
| rugby | form 15pp+ below price | 541 | 63 | +2.2pp | +0.4 | -1.2% |
| rugby | form 5-15pp above | 520 | 59 | +2.6pp | +0.7 | -4.6% |
| rugby | form 5-15pp below | 464 | 59 | -3.5pp | -0.9 | -17.4% |
| rugby | form within 5pp | 510 | 52 | -0.8pp | -0.7 | -6.7% |
| volleyball | form 15pp+ above price | 123 | 123 | -1.8pp | -0.5 | -16.6% |
| volleyball | form 15pp+ below price | 166 | 166 | +3.9pp | +1.2 | +0.3% |
| volleyball | form 5-15pp above | 206 | 206 | +2.8pp | +0.8 | -5.8% |
| volleyball | form 5-15pp below | 221 | 221 | -1.7pp | -0.5 | -9.7% |
| volleyball | form within 5pp | 306 | 160 | -0.4pp | -0.8 | -5.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
