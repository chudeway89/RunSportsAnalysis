# What the engine has learned (auto, 2027-01-01 02:29 UTC)

Rebuilt every night by `engine/learn.py` from **5,688,183 settled outcomes** on every market of every fixture (2026-10-12 to 2027-01-01). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (27 of 1430 slices; chance alone would give about 3.9)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,387 | -0.6pp | -4.7 | -0.6pp / -0.5pp | -23.1% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 7,046 | +1.6pp | +4.7 | +1.7pp / +1.4pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,118 | +1.7pp | +4.4 | +1.6pp / +2.1pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,224 | -3.7pp | -4.0 | -4.2pp / -2.5pp | -42.4% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,709 | +3.5pp | +3.8 | +3.3pp / +3.9pp | -0.3% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,287 | -3.8pp | -3.8 | -3.4pp / -4.9pp | -10.4% | -2.3pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,764 | -1.5pp | -3.7 | -1.3pp / -1.9pp | -34.2% | -1.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,747 | +2.3pp | +3.7 | +2.6pp / +1.7pp | -4.7% | +1.8pp |
| football | Winning Margin | other | 2.20-3.99 | 4,076 | +2.1pp | +3.6 | +2.1pp / +2.2pp | -5.1% | +1.6pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,374 | -0.4pp | -3.4 | -0.4pp / -0.4pp | -27.1% | -0.4pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,176 | -0.8pp | -3.3 | -0.7pp / -1.1pp | -39.1% | -0.6pp |
| football | 1X2 | Away | 1.60-2.19 | 2,078 | +3.6pp | +3.3 | +3.4pp / +4.1pp | +0.8% | +2.1pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,262 | -3.5pp | -3.3 | -3.2pp / -4.1pp | -13.3% | -2.1pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 861 | +5.5pp | +3.3 | +5.8pp / +4.8pp | +2.5% | +2.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 998 | -5.0pp | -3.2 | -4.9pp / -5.4pp | -16.4% | -2.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,135 | -3.4pp | -3.2 | -3.0pp / -4.6pp | -14.3% | -2.0pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,070 | -3.4pp | -3.2 | -3.4pp / -3.6pp | -18.3% | -2.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 994 | +4.9pp | +3.2 | +4.5pp / +5.7pp | +1.8% | +2.0pp |
| football | GG/NG | No | 1.30-1.59 | 1,109 | -4.7pp | -3.1 | -4.6pp / -4.9pp | -14.3% | -2.0pp |
| football | Away Team Total Corners | Over | <1.30 | 1,719 | -3.2pp | -3.1 | -2.7pp / -4.2pp | -7.8% | -1.7pp |
| football | Away Team Total Corners | Under | 4.00+ | 989 | +4.1pp | +3.1 | +2.8pp / +7.4pp | +2.9% | +1.6pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,361 | -1.3pp | -3.1 | -1.2pp / -1.8pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,361 | +1.3pp | +3.1 | +1.2pp / +1.8pp | -5.2% | +1.2pp |
| football | Asian Handicap 0.5 | Away giving | 1.60-2.19 | 2,168 | +3.3pp | +3.1 | +3.0pp / +4.0pp | -1.5% | +1.9pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,627 | +2.3pp | +3.1 | +2.6pp / +1.3pp | -5.0% | +1.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 884 | +5.1pp | +3.0 | +6.1pp / +2.8pp | +0.9% | +1.9pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,186 | +0.0pp | +3.0 | +0.0pp / +0.0pp | -35.3% | +0.0pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| basketball | 171,605 | 2,521 | +0.050 | 0.036 | +1.4 | 0.000 |
| football | 161,455 | 4,390 | -0.006 | 0.020 | -0.3 | 0.000 |
| ice hockey | 40,833 | 1,710 | +0.092 | 0.062 | +1.5 | 0.000 |
| american football | 4,774 | 206 | -0.045 | 0.157 | -0.3 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,167 | 625 | +0.032 | 0.129 | +0.2 | 0.000 |
| cricket | 306 | 157 | +0.264 | 0.322 | +0.8 | 0.000 |
| baseball | 293 | 73 | -0.439 | 0.319 | -1.4 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 50,402 | 7,920 | +0.7pp | +1.5 | -6.9% |
| all sports | form 15pp+ below price | 48,455 | 7,781 | -0.9pp | -1.7 | -8.2% |
| all sports | form 5-15pp above | 84,512 | 9,000 | +0.2pp | +0.5 | -7.3% |
| all sports | form 5-15pp below | 83,902 | 9,041 | -0.0pp | -0.1 | -7.3% |
| all sports | form within 5pp | 116,441 | 8,644 | +0.0pp | +0.4 | -7.4% |
| american football | form 15pp+ above price | 652 | 158 | +1.4pp | +0.4 | -4.4% |
| american football | form 15pp+ below price | 658 | 159 | -1.7pp | -0.4 | -9.7% |
| american football | form 5-15pp above | 994 | 197 | -2.6pp | -0.9 | -12.3% |
| american football | form 5-15pp below | 1,000 | 197 | +2.7pp | +1.0 | -2.1% |
| american football | form within 5pp | 1,470 | 182 | -0.1pp | -1.4 | -7.6% |
| baseball | form 15pp+ above price | 37 | 31 | -2.7pp | -0.3 | -12.1% |
| baseball | form 15pp+ below price | 38 | 31 | +1.3pp | +0.2 | -6.2% |
| baseball | form 5-15pp above | 68 | 50 | -11.3pp | -1.8 | -27.5% |
| baseball | form 5-15pp below | 66 | 49 | +12.6pp | +2.0 | +17.3% |
| baseball | form within 5pp | 84 | 36 | -0.0pp | -0.2 | -8.1% |
| basketball | form 15pp+ above price | 21,741 | 2,222 | +1.2pp | +1.3 | -4.9% |
| basketball | form 15pp+ below price | 22,244 | 2,230 | -1.3pp | -1.4 | -9.3% |
| basketball | form 5-15pp above | 37,661 | 2,481 | +0.3pp | +0.5 | -6.5% |
| basketball | form 5-15pp below | 37,676 | 2,482 | -0.3pp | -0.5 | -7.5% |
| basketball | form within 5pp | 52,283 | 2,366 | -0.0pp | -0.4 | -7.1% |
| cricket | form 15pp+ below price | 39 | 39 | -1.7pp | -0.2 | -4.9% |
| cricket | form 5-15pp above | 57 | 57 | +1.1pp | +0.2 | -5.5% |
| cricket | form 5-15pp below | 66 | 66 | -1.9pp | -0.3 | -10.8% |
| cricket | form within 5pp | 115 | 64 | -0.4pp | -0.3 | -5.9% |
| football | form 15pp+ above price | 23,506 | 4,116 | +0.1pp | +0.2 | -9.3% |
| football | form 15pp+ below price | 21,106 | 3,905 | -0.3pp | -0.5 | -7.1% |
| football | form 5-15pp above | 35,088 | 4,287 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 34,648 | 4,294 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 47,107 | 4,191 | +0.1pp | +0.7 | -7.7% |
| ice hockey | form 15pp+ above price | 3,428 | 1,151 | +2.1pp | +1.4 | -2.6% |
| ice hockey | form 15pp+ below price | 3,546 | 1,162 | -2.2pp | -1.5 | -9.6% |
| ice hockey | form 5-15pp above | 9,786 | 1,627 | +0.7pp | +0.9 | -5.4% |
| ice hockey | form 5-15pp below | 9,625 | 1,631 | -0.7pp | -0.8 | -8.1% |
| ice hockey | form within 5pp | 14,448 | 1,567 | +0.0pp | +0.6 | -7.1% |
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
