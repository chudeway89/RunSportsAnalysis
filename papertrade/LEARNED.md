# What the engine has learned (auto, 2026-12-29 19:10 UTC)

Rebuilt every night by `engine/learn.py` from **5,579,476 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-29). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (24 of 1393 slices; chance alone would give about 3.8)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,276 | -0.6pp | -4.7 | -0.7pp / -0.3pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,937 | +1.6pp | +4.6 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 7,008 | +1.8pp | +4.4 | +1.4pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,212 | -3.7pp | -3.9 | -4.9pp / -1.2pp | -42.2% | -1.6pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,642 | +3.6pp | +3.9 | +3.4pp / +4.0pp | -0.1% | +2.3pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,231 | -3.9pp | -3.8 | -3.6pp / -4.4pp | -10.5% | -2.3pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,654 | -1.5pp | -3.7 | -1.2pp / -2.2pp | -34.2% | -1.2pp |
| football | Winning Margin | other | 2.20-3.99 | 4,013 | +2.2pp | +3.7 | +2.3pp / +2.0pp | -4.8% | +1.6pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,695 | +2.3pp | +3.6 | +2.6pp / +1.6pp | -4.9% | +1.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,263 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.1% | -0.4pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,066 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.2% | -0.6pp |
| football | Away Team Total Corners | Under | 4.00+ | 972 | +4.3pp | +3.3 | +2.7pp / +7.5pp | +4.3% | +1.7pp |
| football | 1X2 | Away | 1.60-2.19 | 2,049 | +3.6pp | +3.2 | +3.6pp / +3.5pp | +0.7% | +2.1pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,231 | -3.4pp | -3.2 | -3.2pp / -3.8pp | -13.2% | -2.0pp |
| football | Goal Range | other | 1.60-2.19 | 4,337 | +2.4pp | +3.2 | +3.4pp / +0.6pp | -4.8% | +1.8pp |
| football | Away Team Total Corners | Over | <1.30 | 1,679 | -3.3pp | -3.2 | -2.4pp / -4.8pp | -7.9% | -1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 7,076 | +0.0pp | +3.1 | +0.0pp / +0.1pp | -35.2% | +0.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,211 | -1.4pp | -3.1 | -0.9pp / -2.2pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,211 | +1.4pp | +3.1 | +0.9pp / +2.2pp | -5.1% | +1.2pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,107 | -3.3pp | -3.1 | -3.2pp / -3.5pp | -14.1% | -1.9pp |
| football | Goal Range | other | 2.20-3.99 | 4,734 | -1.5pp | -3.0 | -2.0pp / -0.4pp | -16.2% | -1.1pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 847 | +5.1pp | +3.0 | +5.1pp / +5.2pp | +1.5% | +1.9pp |
| basketball | Over/Under (incl. overtime) 167.5 | Over | 1.60-2.19 | 952 | -4.8pp | -3.0 | -4.5pp / -5.5pp | -16.0% | -1.9pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,983 | +1.5pp | +3.0 | +1.2pp / +2.2pp | -9.2% | +1.2pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 154,729 | 4,237 | -0.008 | 0.021 | -0.4 | 0.000 |
| basketball | 146,816 | 2,169 | +0.064 | 0.039 | +1.6 | 0.000 |
| ice hockey | 36,428 | 1,520 | +0.098 | 0.065 | +1.5 | 0.000 |
| american football | 4,509 | 197 | -0.112 | 0.165 | -0.7 | 0.000 |
| rugby | 3,279 | 71 | -0.020 | 0.121 | -0.2 | 0.000 |
| volleyball | 1,101 | 592 | -0.017 | 0.132 | -0.1 | 0.000 |
| cricket | 286 | 147 | +0.256 | 0.329 | +0.8 | 0.000 |
| baseball | 273 | 67 | -0.511 | 0.327 | -1.6 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 45,892 | 7,307 | +0.8pp | +1.6 | -6.8% |
| all sports | form 15pp+ below price | 43,829 | 7,168 | -1.0pp | -1.8 | -8.5% |
| all sports | form 5-15pp above | 76,536 | 8,287 | +0.2pp | +0.7 | -7.2% |
| all sports | form 5-15pp below | 75,935 | 8,330 | -0.1pp | -0.2 | -7.5% |
| all sports | form within 5pp | 105,229 | 7,975 | +0.0pp | +0.3 | -7.4% |
| american football | form 15pp+ above price | 605 | 151 | -0.2pp | -0.0 | -7.3% |
| american football | form 15pp+ below price | 610 | 152 | -0.2pp | -0.0 | -6.7% |
| american football | form 5-15pp above | 943 | 190 | -3.0pp | -1.1 | -13.1% |
| american football | form 5-15pp below | 949 | 190 | +3.2pp | +1.1 | -1.2% |
| american football | form within 5pp | 1,402 | 175 | -0.1pp | -1.4 | -7.7% |
| baseball | form 5-15pp above | 66 | 48 | -11.7pp | -1.9 | -29.2% |
| baseball | form 5-15pp below | 64 | 47 | +13.1pp | +2.1 | +17.4% |
| baseball | form within 5pp | 80 | 34 | +0.0pp | +0.2 | -8.1% |
| basketball | form 15pp+ above price | 18,595 | 1,904 | +1.7pp | +1.7 | -4.1% |
| basketball | form 15pp+ below price | 19,014 | 1,912 | -1.7pp | -1.7 | -10.2% |
| basketball | form 5-15pp above | 32,271 | 2,134 | +0.5pp | +0.7 | -6.1% |
| basketball | form 5-15pp below | 32,259 | 2,135 | -0.5pp | -0.7 | -7.9% |
| basketball | form within 5pp | 44,677 | 2,042 | -0.0pp | -0.7 | -7.1% |
| cricket | form 15pp+ below price | 37 | 37 | +1.2pp | +0.2 | +0.2% |
| cricket | form 5-15pp above | 52 | 52 | +2.1pp | +0.3 | -5.0% |
| cricket | form 5-15pp below | 62 | 62 | -3.9pp | -0.7 | -15.3% |
| cricket | form within 5pp | 107 | 60 | -0.5pp | -0.3 | -7.4% |
| football | form 15pp+ above price | 22,612 | 3,969 | +0.0pp | +0.1 | -9.5% |
| football | form 15pp+ below price | 20,201 | 3,762 | -0.3pp | -0.4 | -7.0% |
| football | form 5-15pp above | 33,631 | 4,135 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 33,208 | 4,143 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 45,077 | 4,042 | +0.1pp | +0.7 | -7.8% |
| ice hockey | form 15pp+ above price | 3,022 | 1,025 | +2.3pp | +1.5 | -2.2% |
| ice hockey | form 15pp+ below price | 3,121 | 1,033 | -2.4pp | -1.6 | -10.1% |
| ice hockey | form 5-15pp above | 8,731 | 1,443 | +0.6pp | +0.7 | -5.5% |
| ice hockey | form 5-15pp below | 8,588 | 1,447 | -0.5pp | -0.6 | -7.7% |
| ice hockey | form within 5pp | 12,966 | 1,391 | +0.0pp | +0.5 | -7.0% |
| rugby | form 15pp+ above price | 867 | 71 | -1.2pp | -0.3 | -10.2% |
| rugby | form 15pp+ below price | 638 | 69 | +2.1pp | +0.4 | -2.1% |
| rugby | form 5-15pp above | 622 | 65 | +4.2pp | +1.2 | -0.0% |
| rugby | form 5-15pp below | 564 | 65 | -5.3pp | -1.5 | -19.4% |
| rugby | form within 5pp | 588 | 58 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 132 | 132 | +0.4pp | +0.1 | -11.0% |
| volleyball | form 15pp+ below price | 176 | 176 | +2.2pp | +0.7 | -2.5% |
| volleyball | form 5-15pp above | 220 | 220 | +3.0pp | +0.9 | -5.9% |
| volleyball | form 5-15pp below | 241 | 241 | -1.8pp | -0.6 | -10.4% |
| volleyball | form within 5pp | 332 | 173 | -0.4pp | -0.8 | -5.5% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
