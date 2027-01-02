# What the engine has learned (auto, 2027-01-02 02:45 UTC)

Rebuilt every night by `engine/learn.py` from **5,723,742 settled outcomes** on every market of every fixture (2026-10-12 to 2027-01-02). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (28 of 1434 slices; chance alone would give about 3.9)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,435 | -0.6pp | -4.9 | -0.6pp / -0.6pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 7,094 | +1.7pp | +4.8 | +1.7pp / +1.6pp | -9.0% | +1.4pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,166 | +1.7pp | +4.2 | +1.6pp / +1.9pp | -1.5% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,233 | -3.7pp | -4.1 | -4.2pp / -2.6pp | -42.5% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,744 | +3.6pp | +3.9 | +3.3pp / +4.2pp | -0.0% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,315 | -3.9pp | -3.9 | -3.4pp / -5.2pp | -10.5% | -2.4pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,762 | +2.3pp | +3.7 | +2.6pp / +1.7pp | -4.7% | +1.8pp |
| football | Winning Margin | other | 2.20-3.99 | 4,096 | +2.2pp | +3.7 | +2.1pp / +2.4pp | -4.9% | +1.6pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,809 | -1.5pp | -3.6 | -1.3pp / -1.7pp | -33.9% | -1.2pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,422 | -0.4pp | -3.5 | -0.4pp / -0.5pp | -27.3% | -0.4pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,224 | -0.8pp | -3.3 | -0.7pp / -1.1pp | -39.1% | -0.6pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,275 | -3.4pp | -3.3 | -3.2pp / -4.1pp | -13.3% | -2.1pp |
| football | 1X2 | Away | 1.60-2.19 | 2,085 | +3.6pp | +3.3 | +3.4pp / +4.0pp | +0.8% | +2.1pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 862 | +5.5pp | +3.3 | +5.8pp / +4.6pp | +2.3% | +2.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,148 | -3.4pp | -3.2 | -3.0pp / -4.5pp | -14.3% | -2.0pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,080 | -3.5pp | -3.2 | -3.4pp / -3.7pp | -18.4% | -2.0pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 1,005 | -5.0pp | -3.2 | -4.9pp / -5.1pp | -16.2% | -2.0pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,658 | +2.3pp | +3.2 | +2.6pp / +1.5pp | -4.9% | +1.7pp |
| football | GG/NG | No | 1.30-1.59 | 1,111 | -4.7pp | -3.1 | -4.6pp / -4.9pp | -14.4% | -2.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,419 | -1.4pp | -3.1 | -1.2pp / -1.9pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,419 | +1.4pp | +3.1 | +1.2pp / +1.9pp | -5.1% | +1.2pp |
| football | Away Team Total Corners | Under | 4.00+ | 994 | +4.1pp | +3.1 | +2.8pp / +7.4pp | +2.9% | +1.6pp |
| football | Away Team Total Corners | Over | <1.30 | 1,742 | -3.1pp | -3.1 | -2.7pp / -4.0pp | -7.7% | -1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,234 | +0.0pp | +3.1 | +0.0pp / +0.0pp | -35.3% | +0.0pp |
| football | Asian Handicap 0.5 | Away giving | 1.60-2.19 | 2,175 | +3.3pp | +3.1 | +3.0pp / +3.8pp | -1.5% | +1.9pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 1,002 | +4.7pp | +3.1 | +4.5pp / +5.2pp | +1.5% | +1.9pp |
| football | GG/NG | Yes | 2.20-3.99 | 884 | +5.1pp | +3.0 | +6.1pp / +2.8pp | +0.9% | +1.9pp |
| football | Goal Range | other | 1.60-2.19 | 4,465 | +2.2pp | +3.0 | +3.0pp / +0.4pp | -5.2% | +1.7pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| basketball | 174,695 | 2,564 | +0.045 | 0.036 | +1.2 | 0.000 |
| football | 164,223 | 4,448 | -0.009 | 0.020 | -0.4 | 0.000 |
| ice hockey | 41,601 | 1,739 | +0.100 | 0.061 | +1.6 | 0.000 |
| american football | 4,860 | 210 | -0.025 | 0.155 | -0.2 | 0.000 |
| rugby | 3,396 | 72 | -0.032 | 0.119 | -0.3 | 0.000 |
| volleyball | 1,173 | 628 | +0.039 | 0.129 | +0.3 | 0.000 |
| cricket | 316 | 162 | +0.267 | 0.319 | +0.8 | 0.000 |
| baseball | 305 | 75 | -0.351 | 0.325 | -1.1 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 51,105 | 8,042 | +0.7pp | +1.4 | -7.0% |
| all sports | form 15pp+ below price | 49,150 | 7,904 | -0.8pp | -1.5 | -8.1% |
| all sports | form 5-15pp above | 86,122 | 9,139 | +0.1pp | +0.4 | -7.3% |
| all sports | form 5-15pp below | 85,478 | 9,181 | +0.0pp | +0.0 | -7.2% |
| all sports | form within 5pp | 118,714 | 8,777 | +0.0pp | +0.2 | -7.4% |
| american football | form 15pp+ above price | 660 | 162 | +1.6pp | +0.4 | -4.2% |
| american football | form 15pp+ below price | 666 | 163 | -1.8pp | -0.5 | -10.1% |
| american football | form 5-15pp above | 1,021 | 201 | -2.1pp | -0.8 | -11.4% |
| american football | form 5-15pp below | 1,027 | 201 | +2.2pp | +0.8 | -3.1% |
| american football | form within 5pp | 1,486 | 185 | -0.1pp | -1.4 | -7.6% |
| baseball | form 15pp+ above price | 41 | 33 | +0.2pp | +0.0 | -6.5% |
| baseball | form 15pp+ below price | 42 | 33 | -1.3pp | -0.2 | -10.7% |
| baseball | form 5-15pp above | 70 | 51 | -11.3pp | -1.9 | -26.9% |
| baseball | form 5-15pp below | 68 | 50 | +12.6pp | +2.1 | +19.3% |
| baseball | form within 5pp | 84 | 36 | -0.0pp | -0.2 | -8.1% |
| basketball | form 15pp+ above price | 22,041 | 2,261 | +1.2pp | +1.3 | -5.0% |
| basketball | form 15pp+ below price | 22,539 | 2,269 | -1.2pp | -1.3 | -9.2% |
| basketball | form 5-15pp above | 38,392 | 2,523 | +0.2pp | +0.3 | -6.7% |
| basketball | form 5-15pp below | 38,404 | 2,524 | -0.2pp | -0.3 | -7.3% |
| basketball | form within 5pp | 53,319 | 2,405 | -0.0pp | -0.4 | -7.1% |
| cricket | form 15pp+ below price | 39 | 39 | -1.7pp | -0.2 | -4.9% |
| cricket | form 5-15pp above | 61 | 61 | +1.0pp | +0.2 | -5.7% |
| cricket | form 5-15pp below | 71 | 71 | -2.4pp | -0.4 | -12.1% |
| cricket | form within 5pp | 116 | 65 | -0.1pp | -0.1 | -5.3% |
| football | form 15pp+ above price | 23,809 | 4,170 | +0.0pp | +0.0 | -9.6% |
| football | form 15pp+ below price | 21,410 | 3,960 | -0.2pp | -0.3 | -6.9% |
| football | form 5-15pp above | 35,721 | 4,345 | -0.2pp | -0.4 | -8.7% |
| football | form 5-15pp below | 35,249 | 4,352 | +0.5pp | +1.2 | -6.8% |
| football | form within 5pp | 48,034 | 4,249 | +0.0pp | +0.6 | -7.7% |
| ice hockey | form 15pp+ above price | 3,489 | 1,173 | +2.2pp | +1.6 | -2.2% |
| ice hockey | form 15pp+ below price | 3,606 | 1,184 | -2.3pp | -1.7 | -9.8% |
| ice hockey | form 5-15pp above | 9,976 | 1,655 | +0.9pp | +1.1 | -5.1% |
| ice hockey | form 5-15pp below | 9,818 | 1,659 | -0.8pp | -1.0 | -8.3% |
| ice hockey | form within 5pp | 14,712 | 1,596 | +0.0pp | +0.4 | -7.1% |
| rugby | form 15pp+ above price | 894 | 72 | -1.8pp | -0.5 | -11.1% |
| rugby | form 15pp+ below price | 662 | 70 | +3.1pp | +0.6 | -0.3% |
| rugby | form 5-15pp above | 644 | 66 | +4.2pp | +1.2 | +0.5% |
| rugby | form 5-15pp below | 583 | 66 | -5.4pp | -1.6 | -18.9% |
| rugby | form within 5pp | 613 | 59 | -0.7pp | -0.7 | -6.0% |
| volleyball | form 15pp+ above price | 142 | 142 | +1.4pp | +0.4 | -9.4% |
| volleyball | form 15pp+ below price | 186 | 186 | +1.3pp | +0.4 | -4.1% |
| volleyball | form 5-15pp above | 237 | 237 | +3.3pp | +1.1 | -4.2% |
| volleyball | form 5-15pp below | 258 | 258 | -2.2pp | -0.8 | -10.7% |
| volleyball | form within 5pp | 350 | 182 | -0.4pp | -0.8 | -5.6% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
