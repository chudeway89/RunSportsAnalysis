# What the engine has learned (auto, 2026-12-30 02:38 UTC)

Rebuilt every night by `engine/learn.py` from **5,622,767 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-30). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (24 of 1403 slices; chance alone would give about 3.8)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,334 | -0.6pp | -4.6 | -0.7pp / -0.4pp | -23.1% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,994 | +1.6pp | +4.6 | +1.9pp / +0.9pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,066 | +1.8pp | +4.4 | +1.3pp / +2.7pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,218 | -3.7pp | -4.0 | -4.7pp / -1.7pp | -42.5% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,687 | +3.6pp | +3.9 | +3.7pp / +3.4pp | -0.0% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,268 | -3.9pp | -3.9 | -3.9pp / -4.0pp | -10.5% | -2.4pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,712 | -1.5pp | -3.8 | -1.1pp / -2.4pp | -34.3% | -1.2pp |
| football | Winning Margin | other | 2.20-3.99 | 4,041 | +2.2pp | +3.6 | +2.2pp / +2.3pp | -4.9% | +1.6pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,710 | +2.3pp | +3.6 | +2.4pp / +1.9pp | -4.9% | +1.7pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,124 | -0.8pp | -3.4 | -0.6pp / -1.2pp | -39.4% | -0.6pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,321 | -0.4pp | -3.3 | -0.4pp / -0.6pp | -27.0% | -0.4pp |
| football | Away Team Total Corners | Under | 4.00+ | 981 | +4.2pp | +3.2 | +3.2pp / +6.3pp | +3.8% | +1.7pp |
| football | Away Team Total Corners | Over | <1.30 | 1,704 | -3.3pp | -3.2 | -3.0pp / -3.8pp | -7.9% | -1.7pp |
| football | 1X2 | Away | 1.60-2.19 | 2,057 | +3.5pp | +3.2 | +2.9pp / +4.6pp | +0.6% | +2.0pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,242 | -3.3pp | -3.2 | -2.9pp / -4.2pp | -13.0% | -2.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 962 | -5.0pp | -3.1 | -4.8pp / -5.4pp | -16.3% | -2.0pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,269 | +1.4pp | +3.1 | +1.1pp / +2.0pp | -5.1% | +1.2pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,269 | -1.4pp | -3.1 | -1.1pp / -2.0pp | -9.8% | -1.2pp |
| football | Goal Range | other | 1.60-2.19 | 4,392 | +2.3pp | +3.1 | +3.3pp / +0.4pp | -5.0% | +1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,134 | +0.0pp | +3.1 | +0.0pp / +0.1pp | -35.2% | +0.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 961 | +4.8pp | +3.1 | +4.0pp / +6.5pp | +1.7% | +1.9pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,116 | -3.3pp | -3.0 | -2.9pp / -4.1pp | -14.0% | -1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 849 | +5.2pp | +3.0 | +5.0pp / +5.4pp | +1.6% | +1.9pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 6,026 | +1.5pp | +3.0 | +1.5pp / +1.8pp | -9.1% | +1.2pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 157,877 | 4,295 | -0.011 | 0.021 | -0.5 | 0.000 |
| basketball | 152,473 | 2,244 | +0.057 | 0.038 | +1.5 | 0.000 |
| ice hockey | 37,156 | 1,553 | +0.103 | 0.065 | +1.6 | 0.000 |
| american football | 4,571 | 199 | -0.064 | 0.163 | -0.4 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,109 | 596 | -0.002 | 0.132 | -0.0 | 0.000 |
| cricket | 290 | 149 | +0.275 | 0.328 | +0.8 | 0.000 |
| baseball | 273 | 67 | -0.511 | 0.327 | -1.6 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 47,115 | 7,461 | +0.8pp | +1.5 | -6.9% |
| all sports | form 15pp+ below price | 45,134 | 7,322 | -0.9pp | -1.7 | -8.3% |
| all sports | form 5-15pp above | 78,625 | 8,454 | +0.1pp | +0.4 | -7.4% |
| all sports | form 5-15pp below | 77,995 | 8,497 | +0.0pp | +0.0 | -7.3% |
| all sports | form within 5pp | 108,159 | 8,138 | +0.0pp | +0.2 | -7.3% |
| american football | form 15pp+ above price | 618 | 153 | +0.5pp | +0.1 | -6.0% |
| american football | form 15pp+ below price | 623 | 154 | -0.9pp | -0.2 | -8.1% |
| american football | form 5-15pp above | 952 | 191 | -2.5pp | -0.9 | -12.2% |
| american football | form 5-15pp below | 958 | 191 | +2.7pp | +1.0 | -2.2% |
| american football | form within 5pp | 1,420 | 177 | -0.1pp | -1.4 | -7.7% |
| baseball | form 5-15pp above | 66 | 48 | -11.7pp | -1.9 | -29.2% |
| baseball | form 5-15pp below | 64 | 47 | +13.1pp | +2.1 | +17.4% |
| baseball | form within 5pp | 80 | 34 | +0.0pp | +0.2 | -8.1% |
| basketball | form 15pp+ above price | 19,339 | 1,974 | +1.5pp | +1.5 | -4.4% |
| basketball | form 15pp+ below price | 19,790 | 1,982 | -1.6pp | -1.6 | -9.9% |
| basketball | form 5-15pp above | 33,475 | 2,208 | +0.3pp | +0.5 | -6.5% |
| basketball | form 5-15pp below | 33,479 | 2,209 | -0.3pp | -0.4 | -7.5% |
| basketball | form within 5pp | 46,390 | 2,114 | -0.0pp | -0.8 | -7.0% |
| cricket | form 15pp+ below price | 37 | 37 | +1.2pp | +0.2 | +0.2% |
| cricket | form 5-15pp above | 53 | 53 | +3.0pp | +0.5 | -3.1% |
| cricket | form 5-15pp below | 63 | 63 | -4.6pp | -0.8 | -16.6% |
| cricket | form within 5pp | 109 | 61 | -0.5pp | -0.3 | -6.6% |
| football | form 15pp+ above price | 23,003 | 4,027 | +0.0pp | +0.0 | -9.6% |
| football | form 15pp+ below price | 20,636 | 3,820 | -0.2pp | -0.4 | -6.9% |
| football | form 5-15pp above | 34,331 | 4,193 | -0.2pp | -0.5 | -8.7% |
| football | form 5-15pp below | 33,864 | 4,201 | +0.5pp | +1.3 | -6.7% |
| football | form within 5pp | 46,043 | 4,099 | +0.1pp | +0.8 | -7.7% |
| ice hockey | form 15pp+ above price | 3,095 | 1,047 | +2.3pp | +1.5 | -2.1% |
| ice hockey | form 15pp+ below price | 3,200 | 1,055 | -2.4pp | -1.6 | -10.0% |
| ice hockey | form 5-15pp above | 8,905 | 1,475 | +0.8pp | +0.9 | -5.2% |
| ice hockey | form 5-15pp below | 8,761 | 1,479 | -0.7pp | -0.8 | -8.0% |
| ice hockey | form within 5pp | 13,195 | 1,421 | +0.1pp | +0.6 | -7.1% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 134 | 134 | +0.6pp | +0.2 | -10.1% |
| volleyball | form 15pp+ below price | 178 | 178 | +2.0pp | +0.6 | -2.6% |
| volleyball | form 5-15pp above | 221 | 221 | +3.3pp | +1.0 | -5.1% |
| volleyball | form 5-15pp below | 242 | 242 | -2.1pp | -0.7 | -10.7% |
| volleyball | form within 5pp | 334 | 174 | -0.4pp | -0.8 | -5.7% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
