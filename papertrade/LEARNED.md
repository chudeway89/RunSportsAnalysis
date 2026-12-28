# What the engine has learned (auto, 2026-12-28 21:50 UTC)

Rebuilt every night by `engine/learn.py` from **5,565,077 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-28). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (23 of 1386 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,264 | -0.6pp | -4.7 | -0.7pp / -0.3pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,926 | +1.6pp | +4.6 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,996 | +1.8pp | +4.4 | +1.4pp / +2.5pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,210 | -3.6pp | -3.9 | -4.9pp / -1.1pp | -42.1% | -1.6pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,640 | +3.6pp | +3.8 | +3.4pp / +3.9pp | -0.1% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,229 | -3.9pp | -3.8 | -3.6pp / -4.4pp | -10.4% | -2.3pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,643 | -1.5pp | -3.7 | -1.2pp / -2.3pp | -34.2% | -1.2pp |
| football | Winning Margin | other | 2.20-3.99 | 4,004 | +2.2pp | +3.7 | +2.3pp / +1.9pp | -4.8% | +1.6pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,682 | +2.3pp | +3.6 | +2.6pp / +1.7pp | -4.8% | +1.8pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,251 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.1% | -0.4pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,227 | -3.4pp | -3.3 | -3.2pp / -3.9pp | -13.3% | -2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,054 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.1% | -0.6pp |
| football | 1X2 | Away | 1.60-2.19 | 2,045 | +3.6pp | +3.2 | +3.6pp / +3.5pp | +0.7% | +2.1pp |
| football | Away Team Total Corners | Under | 4.00+ | 970 | +4.3pp | +3.2 | +2.7pp / +7.3pp | +4.1% | +1.7pp |
| football | Goal Range | other | 1.60-2.19 | 4,333 | +2.4pp | +3.1 | +3.4pp / +0.5pp | -4.9% | +1.8pp |
| football | Away Team Total Corners | Over | <1.30 | 1,677 | -3.3pp | -3.1 | -2.4pp / -4.7pp | -7.8% | -1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,064 | +0.0pp | +3.1 | +0.0pp / +0.1pp | -35.2% | +0.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,103 | -3.4pp | -3.1 | -3.2pp / -3.6pp | -14.2% | -2.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,184 | -1.4pp | -3.1 | -0.9pp / -2.2pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,184 | +1.4pp | +3.1 | +0.9pp / +2.2pp | -5.1% | +1.2pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,976 | +1.6pp | +3.0 | +1.2pp / +2.3pp | -9.1% | +1.2pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,039 | -3.3pp | -3.0 | -3.7pp / -2.6pp | -18.1% | -1.9pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 948 | -4.9pp | -3.0 | -4.5pp / -5.5pp | -16.0% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 153,862 | 4,211 | -0.007 | 0.021 | -0.3 | 0.000 |
| basketball | 144,042 | 2,128 | +0.061 | 0.040 | +1.5 | 0.000 |
| ice hockey | 35,406 | 1,482 | +0.069 | 0.066 | +1.0 | 0.000 |
| american football | 4,429 | 194 | -0.127 | 0.167 | -0.8 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,081 | 581 | -0.032 | 0.133 | -0.2 | 0.000 |
| cricket | 282 | 145 | +0.273 | 0.329 | +0.8 | 0.000 |
| baseball | 263 | 62 | -0.565 | 0.330 | -1.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 45,264 | 7,218 | +0.7pp | +1.5 | -7.0% |
| all sports | form 15pp+ below price | 43,237 | 7,079 | -0.9pp | -1.7 | -8.3% |
| all sports | form 5-15pp above | 75,531 | 8,171 | +0.2pp | +0.5 | -7.3% |
| all sports | form 5-15pp below | 74,947 | 8,213 | -0.0pp | -0.1 | -7.3% |
| all sports | form within 5pp | 103,665 | 7,864 | +0.0pp | +0.2 | -7.4% |
| american football | form 15pp+ above price | 597 | 149 | -0.7pp | -0.2 | -8.2% |
| american football | form 15pp+ below price | 602 | 150 | +0.3pp | +0.1 | -5.8% |
| american football | form 5-15pp above | 923 | 187 | -3.2pp | -1.1 | -13.4% |
| american football | form 5-15pp below | 928 | 187 | +3.3pp | +1.2 | -0.9% |
| american football | form within 5pp | 1,379 | 172 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 63 | 45 | -13.2pp | -2.1 | -31.9% |
| baseball | form 5-15pp below | 61 | 44 | +14.7pp | +2.3 | +20.7% |
| baseball | form within 5pp | 76 | 32 | +0.0pp | +1.2 | -8.3% |
| basketball | form 15pp+ above price | 18,238 | 1,870 | +1.6pp | +1.5 | -4.2% |
| basketball | form 15pp+ below price | 18,651 | 1,877 | -1.6pp | -1.6 | -9.9% |
| basketball | form 5-15pp above | 31,717 | 2,093 | +0.5pp | +0.7 | -6.2% |
| basketball | form 5-15pp below | 31,709 | 2,095 | -0.5pp | -0.7 | -7.9% |
| basketball | form within 5pp | 43,727 | 2,003 | -0.0pp | -0.7 | -7.1% |
| cricket | form 15pp+ below price | 37 | 37 | +1.2pp | +0.2 | +0.2% |
| cricket | form 5-15pp above | 51 | 51 | +2.8pp | +0.4 | -3.1% |
| cricket | form 5-15pp below | 61 | 61 | -4.5pp | -0.7 | -16.2% |
| cricket | form within 5pp | 105 | 59 | -0.5pp | -0.3 | -7.3% |
| football | form 15pp+ above price | 22,461 | 3,944 | +0.1pp | +0.1 | -9.5% |
| football | form 15pp+ below price | 20,088 | 3,738 | -0.3pp | -0.5 | -7.1% |
| football | form 5-15pp above | 33,441 | 4,109 | -0.1pp | -0.3 | -8.7% |
| football | form 5-15pp below | 33,026 | 4,117 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 44,846 | 4,016 | +0.0pp | +0.7 | -7.8% |
| ice hockey | form 15pp+ above price | 2,911 | 998 | +1.8pp | +1.2 | -3.3% |
| ice hockey | form 15pp+ below price | 3,014 | 1,006 | -1.9pp | -1.2 | -9.2% |
| ice hockey | form 5-15pp above | 8,498 | 1,405 | +0.3pp | +0.4 | -6.0% |
| ice hockey | form 5-15pp below | 8,363 | 1,409 | -0.2pp | -0.2 | -7.1% |
| ice hockey | form within 5pp | 12,620 | 1,355 | +0.0pp | +0.4 | -7.0% |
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
