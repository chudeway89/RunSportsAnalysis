# What the engine has learned (auto, 2026-12-30 18:41 UTC)

Rebuilt every night by `engine/learn.py` from **5,640,172 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-30). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (26 of 1415 slices; chance alone would give about 3.8)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,346 | -0.6pp | -4.6 | -0.7pp / -0.3pp | -23.0% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 7,006 | +1.6pp | +4.6 | +1.9pp / +0.9pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,077 | +1.8pp | +4.4 | +1.3pp / +2.6pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,221 | -3.7pp | -4.0 | -4.7pp / -1.6pp | -42.3% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,688 | +3.6pp | +3.9 | +3.7pp / +3.5pp | +0.0% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,268 | -3.9pp | -3.9 | -3.9pp / -4.0pp | -10.5% | -2.4pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,723 | -1.5pp | -3.8 | -1.1pp / -2.4pp | -34.2% | -1.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,732 | +2.3pp | +3.7 | +2.4pp / +2.1pp | -4.7% | +1.8pp |
| football | Winning Margin | other | 2.20-3.99 | 4,051 | +2.1pp | +3.6 | +2.2pp / +2.1pp | -5.0% | +1.6pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,135 | -0.8pp | -3.4 | -0.6pp / -1.2pp | -39.5% | -0.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,333 | -0.4pp | -3.3 | -0.4pp / -0.6pp | -27.0% | -0.4pp |
| football | Away Team Total Corners | Over | <1.30 | 1,705 | -3.3pp | -3.2 | -3.0pp / -3.9pp | -7.9% | -1.8pp |
| football | Away Team Total Corners | Under | 4.00+ | 981 | +4.2pp | +3.2 | +3.2pp / +6.3pp | +3.8% | +1.7pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 858 | +5.4pp | +3.2 | +5.0pp / +6.2pp | +2.3% | +2.0pp |
| football | 1X2 | Away | 1.60-2.19 | 2,064 | +3.5pp | +3.2 | +2.9pp / +4.5pp | +0.5% | +2.0pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,249 | -3.3pp | -3.2 | -2.9pp / -4.1pp | -13.0% | -2.0pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,305 | +1.4pp | +3.1 | +1.1pp / +2.0pp | -5.1% | +1.2pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,305 | -1.4pp | -3.1 | -1.1pp / -2.0pp | -9.8% | -1.2pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 972 | -4.9pp | -3.1 | -4.8pp / -5.3pp | -16.2% | -1.9pp |
| football | GG/NG | No | 1.30-1.59 | 1,106 | -4.6pp | -3.1 | -3.8pp / -6.2pp | -14.3% | -2.0pp |
| football | Goal Range | other | 1.60-2.19 | 4,396 | +2.3pp | +3.1 | +3.3pp / +0.4pp | -5.0% | +1.7pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 970 | +4.9pp | +3.1 | +4.0pp / +6.5pp | +1.7% | +1.9pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,145 | +0.0pp | +3.1 | +0.0pp / +0.1pp | -35.2% | +0.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,123 | -3.3pp | -3.0 | -2.9pp / -4.0pp | -14.0% | -1.9pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 6,031 | +1.5pp | +3.0 | +1.5pp / +1.8pp | -9.1% | +1.2pp |
| football | GG/NG | Yes | 2.20-3.99 | 880 | +5.0pp | +3.0 | +5.3pp / +4.5pp | +0.8% | +1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 158,966 | 4,332 | -0.009 | 0.021 | -0.5 | 0.000 |
| basketball | 157,876 | 2,317 | +0.057 | 0.038 | +1.5 | 0.000 |
| ice hockey | 37,873 | 1,580 | +0.103 | 0.064 | +1.6 | 0.000 |
| american football | 4,599 | 200 | -0.067 | 0.163 | -0.4 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,131 | 607 | +0.008 | 0.131 | +0.1 | 0.000 |
| cricket | 302 | 155 | +0.258 | 0.322 | +0.8 | 0.000 |
| baseball | 273 | 67 | -0.511 | 0.327 | -1.6 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 48,253 | 7,592 | +0.8pp | +1.6 | -6.8% |
| all sports | form 15pp+ below price | 46,240 | 7,450 | -1.0pp | -1.8 | -8.4% |
| all sports | form 5-15pp above | 80,192 | 8,601 | +0.1pp | +0.3 | -7.4% |
| all sports | form 5-15pp below | 79,556 | 8,643 | +0.0pp | +0.0 | -7.2% |
| all sports | form within 5pp | 110,058 | 8,267 | +0.0pp | +0.3 | -7.3% |
| american football | form 15pp+ above price | 619 | 154 | +0.4pp | +0.1 | -6.1% |
| american football | form 15pp+ below price | 624 | 155 | -0.8pp | -0.2 | -7.9% |
| american football | form 5-15pp above | 965 | 192 | -2.5pp | -0.9 | -12.2% |
| american football | form 5-15pp below | 971 | 192 | +2.7pp | +1.0 | -2.2% |
| american football | form within 5pp | 1,420 | 177 | -0.1pp | -1.4 | -7.7% |
| baseball | form 5-15pp above | 66 | 48 | -11.7pp | -1.9 | -29.2% |
| baseball | form 5-15pp below | 64 | 47 | +13.1pp | +2.1 | +17.4% |
| baseball | form within 5pp | 80 | 34 | +0.0pp | +0.2 | -8.1% |
| basketball | form 15pp+ above price | 20,228 | 2,043 | +1.5pp | +1.6 | -4.4% |
| basketball | form 15pp+ below price | 20,684 | 2,051 | -1.5pp | -1.6 | -9.8% |
| basketball | form 5-15pp above | 34,599 | 2,280 | +0.3pp | +0.4 | -6.6% |
| basketball | form 5-15pp below | 34,603 | 2,281 | -0.3pp | -0.4 | -7.4% |
| basketball | form within 5pp | 47,762 | 2,180 | -0.0pp | -0.9 | -7.0% |
| cricket | form 15pp+ below price | 39 | 39 | -1.7pp | -0.2 | -4.9% |
| cricket | form 5-15pp above | 57 | 57 | +1.1pp | +0.2 | -5.5% |
| cricket | form 5-15pp below | 66 | 66 | -1.9pp | -0.3 | -10.8% |
| cricket | form within 5pp | 111 | 62 | -0.5pp | -0.3 | -6.7% |
| football | form 15pp+ above price | 23,176 | 4,063 | +0.0pp | +0.1 | -9.5% |
| football | form 15pp+ below price | 20,770 | 3,852 | -0.3pp | -0.4 | -7.0% |
| football | form 5-15pp above | 34,565 | 4,230 | -0.2pp | -0.5 | -8.7% |
| football | form 5-15pp below | 34,100 | 4,238 | +0.5pp | +1.2 | -6.8% |
| football | form within 5pp | 46,355 | 4,134 | +0.1pp | +0.8 | -7.7% |
| ice hockey | form 15pp+ above price | 3,166 | 1,068 | +2.4pp | +1.6 | -1.9% |
| ice hockey | form 15pp+ below price | 3,272 | 1,076 | -2.4pp | -1.7 | -10.0% |
| ice hockey | form 5-15pp above | 9,091 | 1,502 | +0.7pp | +0.9 | -5.3% |
| ice hockey | form 5-15pp below | 8,940 | 1,506 | -0.6pp | -0.7 | -7.9% |
| ice hockey | form within 5pp | 13,404 | 1,446 | +0.1pp | +0.7 | -7.1% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 137 | 137 | +1.2pp | +0.3 | -8.8% |
| volleyball | form 15pp+ below price | 181 | 181 | +1.5pp | +0.5 | -3.5% |
| volleyball | form 5-15pp above | 227 | 227 | +2.7pp | +0.9 | -6.0% |
| volleyball | form 5-15pp below | 248 | 248 | -1.6pp | -0.6 | -9.9% |
| volleyball | form within 5pp | 338 | 176 | -0.4pp | -0.8 | -5.6% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
