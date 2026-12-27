# What the engine has learned (auto, 2026-12-27 01:27 UTC)

Rebuilt every night by `engine/learn.py` from **5,481,494 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-27). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (17 of 1364 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,186 | -0.6pp | -4.7 | -0.7pp / -0.3pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,851 | +1.6pp | +4.5 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,919 | +1.7pp | +4.1 | +1.4pp / +2.3pp | -1.5% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,201 | -3.7pp | -4.0 | -4.9pp / -1.4pp | -42.5% | -1.6pp |
| football | Winning Margin | other | 2.20-3.99 | 3,961 | +2.3pp | +3.8 | +2.4pp / +2.0pp | -4.5% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,207 | -3.9pp | -3.8 | -3.7pp / -4.2pp | -10.4% | -2.3pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,613 | +3.5pp | +3.7 | +3.4pp / +3.6pp | -0.5% | +2.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,621 | +2.4pp | +3.7 | +2.7pp / +1.7pp | -4.7% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,567 | -1.4pp | -3.5 | -1.1pp / -2.0pp | -33.7% | -1.2pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,173 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.1% | -0.4pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,210 | -3.4pp | -3.2 | -3.2pp / -3.8pp | -13.1% | -2.0pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,976 | -0.8pp | -3.2 | -0.6pp / -1.2pp | -38.9% | -0.6pp |
| football | 1X2 | Away | 1.60-2.19 | 2,031 | +3.5pp | +3.1 | +3.6pp / +3.1pp | +0.6% | +2.0pp |
| football | Away Team Total Corners | Under | 4.00+ | 963 | +4.1pp | +3.1 | +2.6pp / +7.1pp | +3.2% | +1.6pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,089 | -3.3pp | -3.0 | -3.3pp / -3.4pp | -14.0% | -1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 817 | +5.2pp | +3.0 | +5.3pp / +5.0pp | +1.7% | +1.8pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,499 | +2.2pp | +3.0 | +2.2pp / +2.4pp | -5.1% | +1.7pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 148,639 | 4,071 | -0.008 | 0.021 | -0.4 | 0.000 |
| basketball | 128,315 | 1,929 | +0.076 | 0.042 | +1.8 | 0.000 |
| ice hockey | 30,823 | 1,288 | +0.093 | 0.072 | +1.3 | 0.000 |
| american football | 4,097 | 182 | -0.084 | 0.172 | -0.5 | 0.000 |
| rugby | 2,256 | 55 | -0.042 | 0.149 | -0.3 | 0.000 |
| volleyball | 982 | 528 | -0.042 | 0.137 | -0.3 | 0.000 |
| cricket | 243 | 125 | +0.236 | 0.355 | +0.7 | 0.000 |
| baseball | 224 | 51 | -0.528 | 0.338 | -1.6 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 42,316 | 6,731 | +0.9pp | +1.7 | -6.7% |
| all sports | form 15pp+ below price | 40,331 | 6,596 | -1.1pp | -2.0 | -8.7% |
| all sports | form 5-15pp above | 69,255 | 7,598 | +0.3pp | +0.8 | -7.1% |
| all sports | form 5-15pp below | 68,707 | 7,634 | -0.1pp | -0.4 | -7.6% |
| all sports | form within 5pp | 94,970 | 7,294 | +0.0pp | +0.1 | -7.4% |
| american football | form 15pp+ above price | 547 | 138 | +0.4pp | +0.1 | -6.2% |
| american football | form 15pp+ below price | 552 | 139 | -0.8pp | -0.2 | -7.8% |
| american football | form 5-15pp above | 849 | 175 | -2.9pp | -1.0 | -12.8% |
| american football | form 5-15pp below | 854 | 175 | +3.0pp | +1.0 | -1.4% |
| american football | form within 5pp | 1,295 | 161 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 55 | 39 | -16.6pp | -2.5 | -37.7% |
| baseball | form 5-15pp below | 54 | 38 | +17.8pp | +2.7 | +26.9% |
| basketball | form 15pp+ above price | 16,710 | 1,699 | +2.0pp | +1.9 | -3.5% |
| basketball | form 15pp+ below price | 17,048 | 1,705 | -2.0pp | -1.9 | -10.8% |
| basketball | form 5-15pp above | 28,053 | 1,894 | +0.7pp | +1.0 | -5.8% |
| basketball | form 5-15pp below | 28,045 | 1,896 | -0.7pp | -1.0 | -8.4% |
| basketball | form within 5pp | 38,459 | 1,807 | -0.0pp | -0.7 | -6.9% |
| cricket | form 15pp+ below price | 32 | 32 | +5.2pp | +0.7 | +5.3% |
| cricket | form 5-15pp above | 42 | 42 | +4.2pp | +0.6 | -1.3% |
| cricket | form 5-15pp below | 53 | 53 | -6.4pp | -1.0 | -19.8% |
| cricket | form within 5pp | 91 | 52 | -0.6pp | -0.3 | -8.2% |
| football | form 15pp+ above price | 21,755 | 3,811 | -0.0pp | -0.0 | -9.6% |
| football | form 15pp+ below price | 19,452 | 3,613 | -0.3pp | -0.4 | -7.0% |
| football | form 5-15pp above | 32,238 | 3,973 | -0.0pp | -0.1 | -8.4% |
| football | form 5-15pp below | 31,829 | 3,980 | +0.4pp | +0.9 | -7.1% |
| football | form within 5pp | 43,365 | 3,879 | +0.1pp | +0.8 | -7.8% |
| ice hockey | form 15pp+ above price | 2,509 | 862 | +2.4pp | +1.5 | -2.0% |
| ice hockey | form 15pp+ below price | 2,605 | 871 | -2.4pp | -1.5 | -9.8% |
| ice hockey | form 5-15pp above | 7,414 | 1,228 | +0.6pp | +0.7 | -5.6% |
| ice hockey | form 5-15pp below | 7,293 | 1,230 | -0.4pp | -0.4 | -7.5% |
| ice hockey | form within 5pp | 11,002 | 1,175 | -0.0pp | -0.0 | -7.3% |
| rugby | form 15pp+ above price | 625 | 55 | -1.4pp | -0.3 | -8.3% |
| rugby | form 15pp+ below price | 454 | 53 | +3.1pp | +0.5 | +1.6% |
| rugby | form 5-15pp above | 406 | 49 | +2.2pp | +0.5 | -3.0% |
| rugby | form 5-15pp below | 366 | 49 | -4.2pp | -0.9 | -16.8% |
| rugby | form within 5pp | 405 | 42 | -0.9pp | -0.6 | -7.0% |
| volleyball | form 15pp+ above price | 118 | 118 | -0.3pp | -0.1 | -13.0% |
| volleyball | form 15pp+ below price | 160 | 160 | +2.7pp | +0.8 | -1.6% |
| volleyball | form 5-15pp above | 198 | 198 | +2.8pp | +0.8 | -6.5% |
| volleyball | form 5-15pp below | 213 | 213 | -1.6pp | -0.5 | -10.0% |
| volleyball | form within 5pp | 293 | 153 | -0.5pp | -0.9 | -5.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
