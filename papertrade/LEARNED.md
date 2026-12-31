# What the engine has learned (auto, 2026-12-31 18:55 UTC)

Rebuilt every night by `engine/learn.py` from **5,683,107 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-31). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (27 of 1428 slices; chance alone would give about 3.9)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,385 | -0.6pp | -4.7 | -0.7pp / -0.4pp | -23.1% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 7,044 | +1.6pp | +4.7 | +1.9pp / +1.0pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,116 | +1.7pp | +4.3 | +1.3pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,223 | -3.7pp | -4.0 | -4.7pp / -1.6pp | -42.4% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,709 | +3.5pp | +3.8 | +3.7pp / +3.1pp | -0.3% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,287 | -3.8pp | -3.8 | -3.9pp / -3.8pp | -10.4% | -2.3pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,762 | -1.5pp | -3.7 | -1.1pp / -2.3pp | -34.1% | -1.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,745 | +2.3pp | +3.7 | +2.4pp / +2.1pp | -4.8% | +1.8pp |
| football | Winning Margin | other | 2.20-3.99 | 4,074 | +2.1pp | +3.6 | +2.2pp / +2.1pp | -5.1% | +1.6pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,372 | -0.4pp | -3.4 | -0.4pp / -0.6pp | -27.1% | -0.4pp |
| football | 1X2 | Away | 1.60-2.19 | 2,078 | +3.6pp | +3.3 | +2.9pp / +4.9pp | +0.8% | +2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,174 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.1% | -0.6pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,262 | -3.5pp | -3.3 | -2.9pp / -4.5pp | -13.3% | -2.1pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 861 | +5.5pp | +3.3 | +5.0pp / +6.5pp | +2.5% | +2.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,135 | -3.4pp | -3.2 | -2.9pp / -4.6pp | -14.3% | -2.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 994 | -5.0pp | -3.2 | -4.8pp / -5.3pp | -16.3% | -2.0pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,070 | -3.4pp | -3.2 | -3.2pp / -3.9pp | -18.3% | -2.0pp |
| football | GG/NG | No | 1.30-1.59 | 1,109 | -4.7pp | -3.1 | -3.8pp / -6.4pp | -14.3% | -2.0pp |
| football | Away Team Total Corners | Over | <1.30 | 1,719 | -3.2pp | -3.1 | -3.0pp / -3.5pp | -7.8% | -1.7pp |
| football | Away Team Total Corners | Under | 4.00+ | 989 | +4.1pp | +3.1 | +3.2pp / +5.7pp | +2.9% | +1.6pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 990 | +4.8pp | +3.1 | +4.0pp / +6.4pp | +1.7% | +1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,359 | -1.3pp | -3.1 | -1.1pp / -1.9pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,359 | +1.3pp | +3.1 | +1.1pp / +1.9pp | -5.2% | +1.2pp |
| football | Asian Handicap 0.5 | Away giving | 1.60-2.19 | 2,168 | +3.3pp | +3.1 | +2.7pp / +4.4pp | -1.5% | +1.9pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,627 | +2.3pp | +3.1 | +2.1pp / +2.7pp | -5.0% | +1.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 884 | +5.1pp | +3.0 | +5.3pp / +4.6pp | +0.9% | +1.9pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,184 | +0.0pp | +3.0 | +0.0pp / +0.1pp | -35.3% | +0.0pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| basketball | 168,734 | 2,471 | +0.051 | 0.037 | +1.4 | 0.000 |
| football | 161,352 | 4,388 | -0.006 | 0.020 | -0.3 | 0.000 |
| ice hockey | 40,381 | 1,694 | +0.094 | 0.062 | +1.5 | 0.000 |
| american football | 4,684 | 203 | -0.051 | 0.158 | -0.3 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,167 | 625 | +0.032 | 0.129 | +0.2 | 0.000 |
| cricket | 306 | 157 | +0.264 | 0.322 | +0.8 | 0.000 |
| baseball | 293 | 73 | -0.439 | 0.319 | -1.4 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 49,985 | 7,862 | +0.7pp | +1.5 | -6.9% |
| all sports | form 15pp+ below price | 48,034 | 7,723 | -0.9pp | -1.7 | -8.2% |
| all sports | form 5-15pp above | 83,722 | 8,931 | +0.2pp | +0.6 | -7.2% |
| all sports | form 5-15pp below | 83,122 | 8,972 | -0.1pp | -0.2 | -7.4% |
| all sports | form within 5pp | 115,333 | 8,585 | +0.0pp | +0.4 | -7.3% |
| american football | form 15pp+ above price | 639 | 156 | +1.0pp | +0.3 | -5.1% |
| american football | form 15pp+ below price | 645 | 157 | -1.3pp | -0.4 | -9.0% |
| american football | form 5-15pp above | 975 | 194 | -2.2pp | -0.8 | -11.6% |
| american football | form 5-15pp below | 981 | 194 | +2.3pp | +0.9 | -2.8% |
| american football | form within 5pp | 1,444 | 179 | -0.1pp | -1.4 | -7.6% |
| baseball | form 15pp+ above price | 37 | 31 | -2.7pp | -0.3 | -12.1% |
| baseball | form 15pp+ below price | 38 | 31 | +1.3pp | +0.2 | -6.2% |
| baseball | form 5-15pp above | 68 | 50 | -11.3pp | -1.8 | -27.5% |
| baseball | form 5-15pp below | 66 | 49 | +12.6pp | +2.0 | +17.3% |
| baseball | form within 5pp | 84 | 36 | -0.0pp | -0.2 | -8.1% |
| basketball | form 15pp+ above price | 21,397 | 2,179 | +1.3pp | +1.3 | -4.9% |
| basketball | form 15pp+ below price | 21,893 | 2,187 | -1.3pp | -1.4 | -9.3% |
| basketball | form 5-15pp above | 37,017 | 2,433 | +0.4pp | +0.6 | -6.3% |
| basketball | form 5-15pp below | 37,037 | 2,434 | -0.4pp | -0.5 | -7.6% |
| basketball | form within 5pp | 51,390 | 2,328 | -0.0pp | -0.4 | -7.1% |
| cricket | form 15pp+ below price | 39 | 39 | -1.7pp | -0.2 | -4.9% |
| cricket | form 5-15pp above | 57 | 57 | +1.1pp | +0.2 | -5.5% |
| cricket | form 5-15pp below | 66 | 66 | -1.9pp | -0.3 | -10.8% |
| cricket | form within 5pp | 115 | 64 | -0.4pp | -0.3 | -5.9% |
| football | form 15pp+ above price | 23,479 | 4,114 | +0.1pp | +0.2 | -9.4% |
| football | form 15pp+ below price | 21,082 | 3,903 | -0.3pp | -0.5 | -7.1% |
| football | form 5-15pp above | 35,068 | 4,285 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 34,631 | 4,292 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 47,092 | 4,189 | +0.1pp | +0.7 | -7.7% |
| ice hockey | form 15pp+ above price | 3,395 | 1,140 | +2.2pp | +1.5 | -2.3% |
| ice hockey | form 15pp+ below price | 3,513 | 1,151 | -2.3pp | -1.6 | -9.8% |
| ice hockey | form 5-15pp above | 9,679 | 1,611 | +0.7pp | +0.9 | -5.5% |
| ice hockey | form 5-15pp below | 9,520 | 1,615 | -0.6pp | -0.8 | -8.0% |
| ice hockey | form within 5pp | 14,274 | 1,551 | +0.0pp | +0.5 | -7.1% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 142 | 142 | +1.4pp | +0.4 | -9.4% |
| volleyball | form 15pp+ below price | 186 | 186 | +1.3pp | +0.4 | -4.1% |
| volleyball | form 5-15pp above | 236 | 236 | +3.1pp | +1.0 | -4.6% |
| volleyball | form 5-15pp below | 257 | 257 | -2.0pp | -0.7 | -10.3% |
| volleyball | form within 5pp | 346 | 180 | -0.4pp | -0.8 | -5.6% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
