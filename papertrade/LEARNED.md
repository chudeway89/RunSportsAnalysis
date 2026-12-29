# What the engine has learned (auto, 2026-12-29 04:23 UTC)

Rebuilt every night by `engine/learn.py` from **5,568,047 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-29). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (24 of 1389 slices; chance alone would give about 3.8)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,266 | -0.6pp | -4.7 | -0.7pp / -0.3pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,927 | +1.6pp | +4.5 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,998 | +1.8pp | +4.4 | +1.4pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,211 | -3.6pp | -3.9 | -4.9pp / -1.1pp | -42.1% | -1.6pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,641 | +3.6pp | +3.8 | +3.4pp / +3.9pp | -0.1% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,230 | -3.9pp | -3.8 | -3.6pp / -4.4pp | -10.4% | -2.3pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,644 | -1.5pp | -3.8 | -1.2pp / -2.3pp | -34.2% | -1.2pp |
| football | Winning Margin | other | 2.20-3.99 | 4,005 | +2.2pp | +3.7 | +2.3pp / +1.9pp | -4.8% | +1.6pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,683 | +2.3pp | +3.6 | +2.6pp / +1.7pp | -4.8% | +1.8pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,253 | -0.4pp | -3.4 | -0.4pp / -0.5pp | -28.1% | -0.4pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,056 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.1% | -0.6pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,227 | -3.4pp | -3.3 | -3.2pp / -3.9pp | -13.3% | -2.1pp |
| football | 1X2 | Away | 1.60-2.19 | 2,045 | +3.6pp | +3.2 | +3.6pp / +3.5pp | +0.7% | +2.1pp |
| football | Away Team Total Corners | Under | 4.00+ | 971 | +4.3pp | +3.2 | +2.7pp / +7.3pp | +4.0% | +1.7pp |
| football | Goal Range | other | 1.60-2.19 | 4,334 | +2.4pp | +3.2 | +3.4pp / +0.5pp | -4.9% | +1.8pp |
| football | Away Team Total Corners | Over | <1.30 | 1,678 | -3.3pp | -3.1 | -2.4pp / -4.7pp | -7.8% | -1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,066 | +0.0pp | +3.1 | +0.0pp / +0.1pp | -35.2% | +0.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,103 | -3.4pp | -3.1 | -3.2pp / -3.6pp | -14.2% | -2.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,186 | -1.3pp | -3.1 | -0.9pp / -2.1pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,186 | +1.3pp | +3.1 | +0.9pp / +2.1pp | -5.1% | +1.2pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,977 | +1.6pp | +3.0 | +1.2pp / +2.3pp | -9.1% | +1.2pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,039 | -3.3pp | -3.0 | -3.7pp / -2.6pp | -18.1% | -1.9pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 948 | -4.9pp | -3.0 | -4.5pp / -5.5pp | -16.0% | -1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 840 | +5.1pp | +3.0 | +5.1pp / +5.2pp | +1.6% | +1.8pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 153,961 | 4,213 | -0.008 | 0.021 | -0.4 | 0.000 |
| basketball | 144,996 | 2,142 | +0.063 | 0.040 | +1.6 | 0.000 |
| ice hockey | 35,789 | 1,497 | +0.084 | 0.066 | +1.3 | 0.000 |
| american football | 4,479 | 196 | -0.117 | 0.165 | -0.7 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,081 | 581 | -0.032 | 0.133 | -0.2 | 0.000 |
| cricket | 282 | 145 | +0.273 | 0.329 | +0.8 | 0.000 |
| baseball | 263 | 62 | -0.565 | 0.330 | -1.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 45,498 | 7,246 | +0.8pp | +1.5 | -6.9% |
| all sports | form 15pp+ below price | 43,455 | 7,106 | -1.0pp | -1.8 | -8.4% |
| all sports | form 5-15pp above | 75,849 | 8,204 | +0.2pp | +0.6 | -7.3% |
| all sports | form 5-15pp below | 75,269 | 8,245 | -0.0pp | -0.1 | -7.4% |
| all sports | form within 5pp | 104,059 | 7,895 | +0.0pp | +0.3 | -7.4% |
| american football | form 15pp+ above price | 605 | 151 | -0.2pp | -0.0 | -7.3% |
| american football | form 15pp+ below price | 610 | 152 | -0.2pp | -0.0 | -6.7% |
| american football | form 5-15pp above | 932 | 189 | -3.3pp | -1.2 | -13.6% |
| american football | form 5-15pp below | 937 | 189 | +3.4pp | +1.2 | -0.7% |
| american football | form within 5pp | 1,395 | 174 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 63 | 45 | -13.2pp | -2.1 | -31.9% |
| baseball | form 5-15pp below | 61 | 44 | +14.7pp | +2.3 | +20.7% |
| baseball | form within 5pp | 76 | 32 | +0.0pp | +1.2 | -8.3% |
| basketball | form 15pp+ above price | 18,402 | 1,884 | +1.6pp | +1.6 | -4.2% |
| basketball | form 15pp+ below price | 18,812 | 1,891 | -1.6pp | -1.6 | -10.0% |
| basketball | form 5-15pp above | 31,912 | 2,107 | +0.5pp | +0.8 | -6.1% |
| basketball | form 5-15pp below | 31,911 | 2,108 | -0.5pp | -0.7 | -7.9% |
| basketball | form within 5pp | 43,959 | 2,016 | -0.0pp | -0.6 | -7.1% |
| cricket | form 15pp+ below price | 37 | 37 | +1.2pp | +0.2 | +0.2% |
| cricket | form 5-15pp above | 51 | 51 | +2.8pp | +0.4 | -3.1% |
| cricket | form 5-15pp below | 61 | 61 | -4.5pp | -0.7 | -16.2% |
| cricket | form within 5pp | 105 | 59 | -0.5pp | -0.3 | -7.3% |
| football | form 15pp+ above price | 22,482 | 3,946 | +0.1pp | +0.1 | -9.5% |
| football | form 15pp+ below price | 20,098 | 3,739 | -0.3pp | -0.5 | -7.1% |
| football | form 5-15pp above | 33,465 | 4,111 | -0.1pp | -0.4 | -8.7% |
| football | form 5-15pp below | 33,047 | 4,119 | +0.5pp | +1.2 | -6.9% |
| football | form within 5pp | 44,869 | 4,018 | +0.1pp | +0.7 | -7.8% |
| ice hockey | form 15pp+ above price | 2,952 | 1,008 | +2.1pp | +1.4 | -2.6% |
| ice hockey | form 15pp+ below price | 3,053 | 1,016 | -2.2pp | -1.5 | -9.7% |
| ice hockey | form 5-15pp above | 8,588 | 1,420 | +0.5pp | +0.6 | -5.8% |
| ice hockey | form 5-15pp below | 8,453 | 1,424 | -0.4pp | -0.4 | -7.5% |
| ice hockey | form within 5pp | 12,743 | 1,369 | +0.0pp | +0.4 | -7.0% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 131 | 131 | +0.1pp | +0.0 | -11.7% |
| volleyball | form 15pp+ below price | 175 | 175 | +2.5pp | +0.8 | -1.9% |
| volleyball | form 5-15pp above | 216 | 216 | +2.9pp | +0.9 | -5.9% |
| volleyball | form 5-15pp below | 235 | 235 | -1.9pp | -0.6 | -10.3% |
| volleyball | form within 5pp | 324 | 169 | -0.4pp | -0.8 | -5.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
