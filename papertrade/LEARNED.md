# What the engine has learned (auto, 2026-12-28 02:04 UTC)

Rebuilt every night by `engine/learn.py` from **5,534,303 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-28). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (20 of 1381 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,230 | -0.6pp | -4.6 | -0.7pp / -0.3pp | -23.1% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,892 | +1.6pp | +4.5 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,962 | +1.7pp | +4.3 | +1.4pp / +2.4pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,206 | -3.6pp | -3.9 | -4.9pp / -0.9pp | -41.9% | -1.6pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,225 | -3.9pp | -3.8 | -3.6pp / -4.3pp | -10.4% | -2.3pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,635 | +3.5pp | +3.8 | +3.4pp / +3.7pp | -0.3% | +2.2pp |
| football | Winning Margin | other | 2.20-3.99 | 3,987 | +2.3pp | +3.7 | +2.3pp / +2.1pp | -4.6% | +1.6pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,663 | +2.4pp | +3.7 | +2.6pp / +1.9pp | -4.6% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,610 | -1.5pp | -3.7 | -1.2pp / -2.2pp | -34.1% | -1.2pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,217 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.2% | -0.4pp |
| football | 1st Half - Multigoals | other | 4.00+ | 7,020 | -0.8pp | -3.3 | -0.6pp / -1.2pp | -39.3% | -0.6pp |
| football | Away Team Total Corners | Under | 4.00+ | 969 | +4.3pp | +3.2 | +2.7pp / +7.4pp | +4.2% | +1.7pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,222 | -3.4pp | -3.2 | -3.2pp / -3.8pp | -13.1% | -2.0pp |
| football | 1X2 | Away | 1.60-2.19 | 2,039 | +3.5pp | +3.2 | +3.6pp / +3.3pp | +0.6% | +2.0pp |
| football | Away Team Total Corners | Over | <1.30 | 1,674 | -3.2pp | -3.1 | -2.4pp / -4.5pp | -7.7% | -1.7pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,098 | -3.3pp | -3.1 | -3.2pp / -3.5pp | -14.1% | -1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,130 | -1.3pp | -3.1 | -0.9pp / -2.1pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,130 | +1.3pp | +3.1 | +0.9pp / +2.1pp | -5.2% | +1.2pp |
| football | Goal Range | other | 1.60-2.19 | 4,318 | +2.3pp | +3.0 | +3.4pp / +0.3pp | -5.1% | +1.7pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,946 | +1.6pp | +3.0 | +1.2pp / +2.2pp | -9.1% | +1.2pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 151,797 | 4,157 | -0.011 | 0.021 | -0.5 | 0.000 |
| basketball | 140,789 | 2,083 | +0.070 | 0.040 | +1.7 | 0.000 |
| ice hockey | 33,182 | 1,380 | +0.086 | 0.069 | +1.2 | 0.000 |
| american football | 4,401 | 193 | -0.137 | 0.167 | -0.8 | 0.000 |
| rugby | 3,217 | 70 | -0.006 | 0.121 | -0.1 | 0.000 |
| volleyball | 1,048 | 563 | -0.070 | 0.135 | -0.5 | 0.000 |
| cricket | 278 | 143 | +0.310 | 0.331 | +0.9 | 0.000 |
| baseball | 252 | 58 | -0.575 | 0.332 | -1.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 44,459 | 7,054 | +0.8pp | +1.6 | -6.9% |
| all sports | form 15pp+ below price | 42,430 | 6,918 | -1.0pp | -1.8 | -8.5% |
| all sports | form 5-15pp above | 73,656 | 7,974 | +0.3pp | +0.7 | -7.2% |
| all sports | form 5-15pp below | 73,112 | 8,012 | -0.1pp | -0.3 | -7.5% |
| all sports | form within 5pp | 101,307 | 7,661 | +0.0pp | +0.0 | -7.4% |
| american football | form 15pp+ above price | 597 | 149 | -0.7pp | -0.2 | -8.2% |
| american football | form 15pp+ below price | 602 | 150 | +0.3pp | +0.1 | -5.8% |
| american football | form 5-15pp above | 913 | 186 | -3.7pp | -1.3 | -14.2% |
| american football | form 5-15pp below | 918 | 186 | +3.8pp | +1.3 | -0.0% |
| american football | form within 5pp | 1,371 | 171 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 59 | 42 | -15.4pp | -2.4 | -35.7% |
| baseball | form 5-15pp below | 58 | 41 | +16.5pp | +2.6 | +24.2% |
| baseball | form within 5pp | 72 | 30 | +0.0pp | +0.9 | -8.2% |
| basketball | form 15pp+ above price | 17,895 | 1,830 | +1.8pp | +1.8 | -3.8% |
| basketball | form 15pp+ below price | 18,291 | 1,838 | -1.9pp | -1.8 | -10.4% |
| basketball | form 5-15pp above | 30,901 | 2,048 | +0.7pp | +1.0 | -5.9% |
| basketball | form 5-15pp below | 30,910 | 2,050 | -0.6pp | -0.9 | -8.3% |
| basketball | form within 5pp | 42,792 | 1,958 | -0.0pp | -0.8 | -7.1% |
| cricket | form 15pp+ below price | 36 | 36 | -0.3pp | -0.0 | -2.7% |
| cricket | form 5-15pp above | 50 | 50 | +3.9pp | +0.6 | -1.2% |
| cricket | form 5-15pp below | 61 | 61 | -4.5pp | -0.7 | -16.2% |
| cricket | form within 5pp | 103 | 58 | -0.5pp | -0.3 | -7.3% |
| football | form 15pp+ above price | 22,182 | 3,892 | -0.1pp | -0.1 | -9.7% |
| football | form 15pp+ below price | 19,833 | 3,691 | -0.2pp | -0.3 | -6.8% |
| football | form 5-15pp above | 32,967 | 4,058 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 32,563 | 4,065 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 44,252 | 3,962 | +0.0pp | +0.6 | -7.8% |
| ice hockey | form 15pp+ above price | 2,742 | 933 | +2.2pp | +1.4 | -2.3% |
| ice hockey | form 15pp+ below price | 2,840 | 940 | -2.3pp | -1.5 | -9.7% |
| ice hockey | form 5-15pp above | 7,954 | 1,315 | +0.4pp | +0.5 | -5.9% |
| ice hockey | form 5-15pp below | 7,831 | 1,317 | -0.3pp | -0.3 | -7.2% |
| ice hockey | form within 5pp | 11,815 | 1,260 | +0.0pp | +0.2 | -7.1% |
| rugby | form 15pp+ above price | 859 | 70 | -0.8pp | -0.2 | -9.3% |
| rugby | form 15pp+ below price | 628 | 68 | +1.4pp | +0.3 | -3.4% |
| rugby | form 5-15pp above | 601 | 64 | +4.5pp | +1.3 | +1.0% |
| rugby | form 5-15pp below | 543 | 64 | -5.7pp | -1.5 | -19.8% |
| rugby | form within 5pp | 586 | 57 | -0.6pp | -0.5 | -5.8% |
| volleyball | form 15pp+ above price | 125 | 125 | -1.5pp | -0.4 | -15.3% |
| volleyball | form 15pp+ below price | 168 | 168 | +3.6pp | +1.1 | -0.0% |
| volleyball | form 5-15pp above | 211 | 211 | +2.9pp | +0.9 | -5.7% |
| volleyball | form 5-15pp below | 228 | 228 | -1.7pp | -0.6 | -10.1% |
| volleyball | form within 5pp | 316 | 165 | -0.4pp | -0.8 | -5.6% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
