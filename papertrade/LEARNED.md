# What the engine has learned (auto, 2026-12-23 02:04 UTC)

Rebuilt every night by `engine/learn.py` from **5,321,845 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-23). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (18 of 1337 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,001 | -0.6pp | -4.8 | -0.7pp / -0.4pp | -23.5% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,673 | +1.6pp | +4.6 | +1.8pp / +1.2pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,737 | +1.8pp | +4.3 | +1.4pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,170 | -3.9pp | -4.1 | -5.0pp / -1.7pp | -43.3% | -1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,143 | -4.0pp | -3.8 | -3.7pp / -4.6pp | -10.5% | -2.4pp |
| football | Winning Margin | other | 2.20-3.99 | 3,845 | +2.3pp | +3.8 | +2.7pp / +1.5pp | -4.2% | +1.7pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,517 | +2.5pp | +3.8 | +2.7pp / +1.9pp | -4.3% | +1.9pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,540 | +3.5pp | +3.7 | +3.5pp / +3.7pp | -0.3% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,393 | -1.5pp | -3.7 | -1.2pp / -2.3pp | -34.1% | -1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,791 | -0.8pp | -3.4 | -0.5pp / -1.4pp | -40.2% | -0.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 797 | +5.8pp | +3.3 | +5.4pp / +6.7pp | +2.8% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 775 | +5.9pp | +3.3 | +5.1pp / +7.5pp | +3.4% | +2.0pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,988 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.6% | -0.4pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.0pp | +4.5% | +1.7pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,783 | +1.7pp | +3.2 | +1.2pp / +2.6pp | -8.6% | +1.3pp |
| football | GG/NG | No | 1.30-1.59 | 1,010 | -4.8pp | -3.1 | -4.1pp / -6.1pp | -14.6% | -1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,745 | -1.4pp | -3.1 | -0.9pp / -2.4pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,745 | +1.4pp | +3.1 | +0.9pp / +2.4pp | -5.1% | +1.2pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 136,855 | 3,770 | -0.011 | 0.022 | -0.5 | 0.000 |
| basketball | 106,983 | 1,640 | +0.093 | 0.045 | +2.1 | 0.000 |
| ice hockey | 26,440 | 1,119 | +0.090 | 0.079 | +1.1 | 0.000 |
| american football | 3,657 | 167 | +0.009 | 0.179 | +0.1 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 825 | 446 | -0.055 | 0.144 | -0.4 | 0.000 |
| cricket | 223 | 114 | +0.157 | 0.359 | +0.4 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 37,749 | 6,045 | +0.8pp | +1.5 | -7.0% |
| all sports | form 15pp+ below price | 35,882 | 5,921 | -1.1pp | -1.8 | -8.7% |
| all sports | form 5-15pp above | 60,884 | 6,791 | +0.6pp | +1.4 | -6.7% |
| all sports | form 5-15pp below | 60,329 | 6,819 | -0.4pp | -0.9 | -8.2% |
| all sports | form within 5pp | 82,381 | 6,518 | +0.0pp | +0.3 | -7.5% |
| american football | form 15pp+ above price | 492 | 128 | +2.1pp | +0.5 | -3.0% |
| american football | form 15pp+ below price | 497 | 129 | -2.5pp | -0.6 | -11.1% |
| american football | form 5-15pp above | 767 | 160 | -1.3pp | -0.4 | -9.7% |
| american football | form 5-15pp below | 772 | 160 | +1.4pp | +0.5 | -4.5% |
| american football | form within 5pp | 1,129 | 147 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 14,274 | 1,459 | +2.1pp | +1.8 | -3.5% |
| basketball | form 15pp+ below price | 14,541 | 1,465 | -2.2pp | -1.9 | -11.3% |
| basketball | form 5-15pp above | 23,414 | 1,610 | +1.4pp | +1.8 | -4.6% |
| basketball | form 5-15pp below | 23,419 | 1,611 | -1.4pp | -1.8 | -10.1% |
| basketball | form within 5pp | 31,335 | 1,528 | -0.0pp | -0.9 | -7.0% |
| cricket | form 15pp+ below price | 30 | 30 | +7.5pp | +0.9 | +8.3% |
| cricket | form 5-15pp above | 41 | 41 | +2.8pp | +0.4 | -4.6% |
| cricket | form 5-15pp below | 49 | 49 | -6.0pp | -0.9 | -19.2% |
| cricket | form within 5pp | 79 | 45 | -0.7pp | -0.3 | -10.1% |
| football | form 15pp+ above price | 20,154 | 3,528 | -0.1pp | -0.2 | -9.9% |
| football | form 15pp+ below price | 18,040 | 3,341 | -0.2pp | -0.3 | -6.9% |
| football | form 5-15pp above | 29,652 | 3,675 | -0.1pp | -0.2 | -8.6% |
| football | form 5-15pp below | 29,210 | 3,683 | +0.5pp | +1.1 | -6.9% |
| football | form within 5pp | 39,799 | 3,591 | +0.1pp | +0.8 | -7.9% |
| ice hockey | form 15pp+ above price | 2,099 | 735 | +2.1pp | +1.2 | -2.8% |
| ice hockey | form 15pp+ below price | 2,190 | 747 | -2.2pp | -1.2 | -9.7% |
| ice hockey | form 5-15pp above | 6,442 | 1,065 | +0.7pp | +0.7 | -5.6% |
| ice hockey | form 5-15pp below | 6,339 | 1,066 | -0.4pp | -0.4 | -7.5% |
| ice hockey | form within 5pp | 9,370 | 1,017 | +0.0pp | +0.3 | -7.1% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 100 | 100 | +0.3pp | +0.1 | -12.4% |
| volleyball | form 15pp+ below price | 140 | 140 | +1.9pp | +0.5 | -2.9% |
| volleyball | form 5-15pp above | 163 | 163 | +1.8pp | +0.5 | -8.4% |
| volleyball | form 5-15pp below | 174 | 174 | -0.0pp | -0.0 | -7.1% |
| volleyball | form within 5pp | 248 | 130 | -0.2pp | -0.4 | -5.5% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
