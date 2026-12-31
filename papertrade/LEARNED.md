# What the engine has learned (auto, 2026-12-31 02:19 UTC)

Rebuilt every night by `engine/learn.py` from **5,670,583 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-31). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (26 of 1425 slices; chance alone would give about 3.8)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,373 | -0.6pp | -4.7 | -0.7pp / -0.4pp | -23.0% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 7,032 | +1.6pp | +4.7 | +1.9pp / +1.0pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,104 | +1.7pp | +4.3 | +1.3pp / +2.5pp | -1.5% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,223 | -3.7pp | -4.0 | -4.7pp / -1.6pp | -42.4% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,705 | +3.4pp | +3.7 | +3.7pp / +2.9pp | -0.5% | +2.2pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,283 | -3.8pp | -3.7 | -3.9pp / -3.6pp | -10.3% | -2.3pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,738 | +2.3pp | +3.7 | +2.4pp / +2.1pp | -4.7% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,750 | -1.5pp | -3.7 | -1.1pp / -2.2pp | -34.0% | -1.2pp |
| football | Winning Margin | other | 2.20-3.99 | 4,065 | +2.1pp | +3.6 | +2.2pp / +2.1pp | -5.0% | +1.6pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,360 | -0.4pp | -3.4 | -0.4pp / -0.6pp | -27.0% | -0.4pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,162 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.0% | -0.6pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 859 | +5.5pp | +3.3 | +5.0pp / +6.4pp | +2.4% | +2.0pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,254 | -3.4pp | -3.2 | -2.9pp / -4.3pp | -13.1% | -2.0pp |
| football | 1X2 | Away | 1.60-2.19 | 2,071 | +3.5pp | +3.2 | +2.9pp / +4.6pp | +0.7% | +2.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 991 | -5.0pp | -3.2 | -4.8pp / -5.5pp | -16.4% | -2.0pp |
| football | Away Team Total Corners | Under | 4.00+ | 989 | +4.1pp | +3.1 | +3.2pp / +5.7pp | +2.9% | +1.6pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 988 | +4.9pp | +3.1 | +4.0pp / +6.4pp | +1.7% | +1.9pp |
| football | GG/NG | No | 1.30-1.59 | 1,108 | -4.6pp | -3.1 | -3.8pp / -6.2pp | -14.3% | -2.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,128 | -3.3pp | -3.1 | -2.9pp / -4.2pp | -14.1% | -2.0pp |
| football | Away Team Total Corners | Over | <1.30 | 1,717 | -3.2pp | -3.1 | -3.0pp / -3.4pp | -7.7% | -1.7pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,336 | -1.3pp | -3.1 | -1.1pp / -1.9pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,336 | +1.3pp | +3.1 | +1.1pp / +1.9pp | -5.2% | +1.2pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,616 | +2.3pp | +3.1 | +2.1pp / +2.6pp | -5.1% | +1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,172 | +0.0pp | +3.0 | +0.0pp / +0.1pp | -35.3% | +0.0pp |
| football | GG/NG | Yes | 2.20-3.99 | 882 | +5.0pp | +3.0 | +5.3pp / +4.6pp | +0.9% | +1.9pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,063 | -3.3pp | -3.0 | -3.2pp / -3.5pp | -18.0% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| basketball | 166,214 | 2,438 | +0.052 | 0.037 | +1.4 | 0.000 |
| football | 160,495 | 4,363 | -0.009 | 0.020 | -0.5 | 0.000 |
| ice hockey | 39,894 | 1,675 | +0.094 | 0.062 | +1.5 | 0.000 |
| american football | 4,654 | 202 | -0.055 | 0.159 | -0.3 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,153 | 618 | +0.011 | 0.129 | +0.1 | 0.000 |
| cricket | 304 | 156 | +0.266 | 0.322 | +0.8 | 0.000 |
| baseball | 273 | 67 | -0.511 | 0.327 | -1.6 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 49,541 | 7,793 | +0.7pp | +1.4 | -7.0% |
| all sports | form 15pp+ below price | 47,590 | 7,655 | -0.9pp | -1.6 | -8.2% |
| all sports | form 5-15pp above | 82,876 | 8,847 | +0.2pp | +0.5 | -7.2% |
| all sports | form 5-15pp below | 82,259 | 8,889 | -0.0pp | -0.1 | -7.3% |
| all sports | form within 5pp | 114,000 | 8,506 | +0.0pp | +0.4 | -7.3% |
| american football | form 15pp+ above price | 639 | 156 | +1.0pp | +0.3 | -5.1% |
| american football | form 15pp+ below price | 645 | 157 | -1.3pp | -0.4 | -9.0% |
| american football | form 5-15pp above | 970 | 193 | -2.5pp | -0.9 | -12.1% |
| american football | form 5-15pp below | 976 | 193 | +2.6pp | +1.0 | -2.3% |
| american football | form within 5pp | 1,424 | 178 | -0.1pp | -1.4 | -7.7% |
| baseball | form 5-15pp above | 66 | 48 | -11.7pp | -1.9 | -29.2% |
| baseball | form 5-15pp below | 64 | 47 | +13.1pp | +2.1 | +17.4% |
| baseball | form within 5pp | 80 | 34 | +0.0pp | +0.2 | -8.1% |
| basketball | form 15pp+ above price | 21,128 | 2,150 | +1.3pp | +1.4 | -4.8% |
| basketball | form 15pp+ below price | 21,623 | 2,158 | -1.4pp | -1.4 | -9.5% |
| basketball | form 5-15pp above | 36,475 | 2,400 | +0.4pp | +0.6 | -6.3% |
| basketball | form 5-15pp below | 36,496 | 2,401 | -0.4pp | -0.6 | -7.6% |
| basketball | form within 5pp | 50,492 | 2,296 | -0.0pp | -0.6 | -7.1% |
| cricket | form 15pp+ below price | 39 | 39 | -1.7pp | -0.2 | -4.9% |
| cricket | form 5-15pp above | 57 | 57 | +1.1pp | +0.2 | -5.5% |
| cricket | form 5-15pp below | 66 | 66 | -1.9pp | -0.3 | -10.8% |
| cricket | form within 5pp | 113 | 63 | -0.5pp | -0.3 | -6.1% |
| football | form 15pp+ above price | 23,358 | 4,092 | +0.0pp | +0.0 | -9.6% |
| football | form 15pp+ below price | 20,963 | 3,883 | -0.2pp | -0.3 | -6.8% |
| football | form 5-15pp above | 34,893 | 4,261 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 34,438 | 4,269 | +0.4pp | +1.1 | -6.8% |
| football | form within 5pp | 46,843 | 4,165 | +0.1pp | +0.9 | -7.7% |
| ice hockey | form 15pp+ above price | 3,349 | 1,128 | +2.2pp | +1.5 | -2.2% |
| ice hockey | form 15pp+ below price | 3,466 | 1,138 | -2.3pp | -1.6 | -9.8% |
| ice hockey | form 5-15pp above | 9,562 | 1,592 | +0.6pp | +0.8 | -5.6% |
| ice hockey | form 5-15pp below | 9,403 | 1,596 | -0.6pp | -0.7 | -7.9% |
| ice hockey | form within 5pp | 14,114 | 1,532 | +0.0pp | +0.6 | -7.1% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 140 | 140 | +0.7pp | +0.2 | -10.7% |
| volleyball | form 15pp+ below price | 184 | 184 | +1.9pp | +0.6 | -3.0% |
| volleyball | form 5-15pp above | 231 | 231 | +3.3pp | +1.1 | -4.1% |
| volleyball | form 5-15pp below | 252 | 252 | -2.2pp | -0.7 | -10.6% |
| volleyball | form within 5pp | 346 | 180 | -0.4pp | -0.8 | -5.6% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
