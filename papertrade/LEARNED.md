# What the engine has learned (auto, 2027-01-01 19:16 UTC)

Rebuilt every night by `engine/learn.py` from **5,719,867 settled outcomes** on every market of every fixture (2026-10-12 to 2027-01-01). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (30 of 1433 slices; chance alone would give about 3.9)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,432 | -0.6pp | -4.9 | -0.6pp / -0.6pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 7,091 | +1.7pp | +4.8 | +1.7pp / +1.6pp | -9.0% | +1.4pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,163 | +1.7pp | +4.3 | +1.6pp / +2.0pp | -1.5% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,233 | -3.7pp | -4.1 | -4.2pp / -2.6pp | -42.5% | -1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,742 | +3.6pp | +3.9 | +3.3pp / +4.1pp | -0.2% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,313 | -3.9pp | -3.9 | -3.4pp / -5.0pp | -10.4% | -2.3pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,760 | +2.3pp | +3.7 | +2.6pp / +1.7pp | -4.7% | +1.8pp |
| football | Winning Margin | other | 2.20-3.99 | 4,095 | +2.2pp | +3.7 | +2.1pp / +2.4pp | -4.9% | +1.6pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,806 | -1.5pp | -3.7 | -1.3pp / -1.8pp | -34.0% | -1.2pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,419 | -0.4pp | -3.5 | -0.4pp / -0.5pp | -27.3% | -0.4pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,274 | -3.5pp | -3.3 | -3.2pp / -4.1pp | -13.3% | -2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,221 | -0.8pp | -3.3 | -0.7pp / -1.1pp | -39.1% | -0.6pp |
| football | 1X2 | Away | 1.60-2.19 | 2,085 | +3.6pp | +3.3 | +3.4pp / +4.0pp | +0.8% | +2.1pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 862 | +5.5pp | +3.3 | +5.8pp / +4.6pp | +2.3% | +2.0pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,147 | -3.5pp | -3.2 | -3.0pp / -4.6pp | -14.3% | -2.0pp |
| football | Double Chance | Home or Draw | 1.60-2.19 | 2,079 | -3.5pp | -3.2 | -3.4pp / -3.8pp | -18.4% | -2.0pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,656 | +2.3pp | +3.2 | +2.6pp / +1.6pp | -4.9% | +1.8pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 1,005 | -5.0pp | -3.2 | -4.9pp / -5.1pp | -16.2% | -2.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,415 | -1.4pp | -3.2 | -1.2pp / -1.9pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,415 | +1.4pp | +3.2 | +1.2pp / +1.9pp | -5.1% | +1.2pp |
| football | GG/NG | No | 1.30-1.59 | 1,111 | -4.7pp | -3.1 | -4.6pp / -4.9pp | -14.4% | -2.0pp |
| football | Away Team Total Corners | Under | 4.00+ | 994 | +4.1pp | +3.1 | +2.8pp / +7.4pp | +2.9% | +1.6pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,231 | +0.0pp | +3.1 | +0.0pp / +0.0pp | -35.3% | +0.0pp |
| football | Away Team Total Corners | Over | <1.30 | 1,742 | -3.1pp | -3.1 | -2.7pp / -4.0pp | -7.7% | -1.7pp |
| football | Asian Handicap 0.5 | Away giving | 1.60-2.19 | 2,175 | +3.3pp | +3.1 | +3.0pp / +3.8pp | -1.5% | +1.9pp |
| basketball | Over/Under (incl. overtime) 167.5 | Under | 1.60-2.19 | 1,002 | +4.7pp | +3.1 | +4.5pp / +5.2pp | +1.5% | +1.9pp |
| football | GG/NG | Yes | 2.20-3.99 | 884 | +5.1pp | +3.0 | +6.1pp / +2.8pp | +0.9% | +1.9pp |
| football | Goal Range | other | 1.60-2.19 | 4,462 | +2.3pp | +3.0 | +3.0pp / +0.5pp | -5.1% | +1.7pp |
| football | Handicap 0:1 | Home level | 2.20-3.99 | 4,784 | -2.0pp | -3.0 | -1.5pp / -3.3pp | -17.6% | -1.5pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 6,099 | +1.5pp | +3.0 | +1.4pp / +1.8pp | -9.3% | +1.2pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| basketball | 173,994 | 2,553 | +0.046 | 0.036 | +1.3 | 0.000 |
| football | 164,040 | 4,444 | -0.009 | 0.020 | -0.5 | 0.000 |
| ice hockey | 41,122 | 1,721 | +0.094 | 0.062 | +1.5 | 0.000 |
| american football | 4,816 | 208 | -0.032 | 0.156 | -0.2 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,173 | 628 | +0.039 | 0.129 | +0.3 | 0.000 |
| cricket | 314 | 161 | +0.277 | 0.319 | +0.9 | 0.000 |
| baseball | 305 | 75 | -0.351 | 0.325 | -1.1 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 50,974 | 8,010 | +0.7pp | +1.4 | -7.0% |
| all sports | form 15pp+ below price | 49,024 | 7,872 | -0.9pp | -1.6 | -8.2% |
| all sports | form 5-15pp above | 85,752 | 9,102 | +0.1pp | +0.3 | -7.4% |
| all sports | form 5-15pp below | 85,108 | 9,144 | +0.0pp | +0.1 | -7.2% |
| all sports | form within 5pp | 118,185 | 8,741 | +0.0pp | +0.4 | -7.3% |
| american football | form 15pp+ above price | 656 | 160 | +1.5pp | +0.4 | -4.2% |
| american football | form 15pp+ below price | 662 | 161 | -1.8pp | -0.5 | -10.0% |
| american football | form 5-15pp above | 1,006 | 199 | -2.2pp | -0.8 | -11.7% |
| american football | form 5-15pp below | 1,012 | 199 | +2.4pp | +0.9 | -2.8% |
| american football | form within 5pp | 1,480 | 183 | -0.1pp | -1.4 | -7.6% |
| baseball | form 15pp+ above price | 41 | 33 | +0.2pp | +0.0 | -6.5% |
| baseball | form 15pp+ below price | 42 | 33 | -1.3pp | -0.2 | -10.7% |
| baseball | form 5-15pp above | 70 | 51 | -11.3pp | -1.9 | -26.9% |
| baseball | form 5-15pp below | 68 | 50 | +12.6pp | +2.1 | +19.3% |
| baseball | form within 5pp | 84 | 36 | -0.0pp | -0.2 | -8.1% |
| basketball | form 15pp+ above price | 21,987 | 2,251 | +1.2pp | +1.3 | -4.9% |
| basketball | form 15pp+ below price | 22,485 | 2,259 | -1.3pp | -1.4 | -9.3% |
| basketball | form 5-15pp above | 38,227 | 2,512 | +0.2pp | +0.3 | -6.7% |
| basketball | form 5-15pp below | 38,243 | 2,513 | -0.2pp | -0.3 | -7.2% |
| basketball | form within 5pp | 53,052 | 2,394 | -0.0pp | -0.5 | -7.1% |
| cricket | form 15pp+ below price | 39 | 39 | -1.7pp | -0.2 | -4.9% |
| cricket | form 5-15pp above | 60 | 60 | +1.8pp | +0.3 | -4.1% |
| cricket | form 5-15pp below | 70 | 70 | -3.1pp | -0.6 | -13.3% |
| cricket | form within 5pp | 116 | 65 | -0.1pp | -0.1 | -5.3% |
| football | form 15pp+ above price | 23,796 | 4,167 | +0.0pp | +0.1 | -9.6% |
| football | form 15pp+ below price | 21,398 | 3,957 | -0.2pp | -0.4 | -6.9% |
| football | form 5-15pp above | 35,678 | 4,341 | -0.2pp | -0.4 | -8.7% |
| football | form 5-15pp below | 35,201 | 4,348 | +0.5pp | +1.3 | -6.8% |
| football | form within 5pp | 47,967 | 4,245 | +0.1pp | +0.7 | -7.7% |
| ice hockey | form 15pp+ above price | 3,456 | 1,157 | +2.1pp | +1.5 | -2.5% |
| ice hockey | form 15pp+ below price | 3,574 | 1,168 | -2.2pp | -1.6 | -9.8% |
| ice hockey | form 5-15pp above | 9,852 | 1,637 | +0.8pp | +1.0 | -5.2% |
| ice hockey | form 5-15pp below | 9,692 | 1,641 | -0.7pp | -0.9 | -8.2% |
| ice hockey | form within 5pp | 14,548 | 1,578 | +0.0pp | +0.6 | -7.1% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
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
