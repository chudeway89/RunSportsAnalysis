# What the engine has learned (auto, 2026-12-12 13:02 UTC)

Rebuilt every night by `engine/learn.py` from **5,256,958 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-12). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (22 of 1314 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,933 | -0.6pp | -4.8 | -0.6pp / -0.6pp | -23.6% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,606 | +1.6pp | +4.6 | +1.7pp / +1.5pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,676 | +1.8pp | +4.5 | +1.5pp / +2.4pp | -1.3% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,158 | -3.9pp | -4.2 | -4.2pp / -3.4pp | -43.5% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,806 | +2.4pp | +3.8 | +2.9pp / +1.6pp | -4.2% | +1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,336 | -1.6pp | -3.8 | -1.2pp / -2.1pp | -34.5% | -1.3pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,483 | +2.5pp | +3.8 | +3.2pp / +1.5pp | -4.3% | +1.9pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,128 | -3.9pp | -3.8 | -3.8pp / -4.2pp | -10.4% | -2.3pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,517 | +3.5pp | +3.7 | +3.8pp / +3.1pp | -0.3% | +2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,728 | -0.8pp | -3.5 | -0.6pp / -1.2pp | -40.7% | -0.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 782 | +5.9pp | +3.3 | +4.2pp / +8.2pp | +2.9% | +2.0pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,920 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.6% | -0.4pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 760 | +6.0pp | +3.3 | +4.2pp / +8.5pp | +3.6% | +2.0pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,733 | +1.7pp | +3.2 | +0.9pp / +2.9pp | -8.4% | +1.4pp |
| football | Away Team Total Corners | Under | 4.00+ | 938 | +4.4pp | +3.2 | +2.6pp / +7.5pp | +4.5% | +1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 6,738 | +0.0pp | +3.1 | +0.0pp / +0.1pp | -35.3% | +0.0pp |
| football | GG/NG | No | 1.30-1.59 | 993 | -4.9pp | -3.1 | -2.6pp / -7.8pp | -14.7% | -1.9pp |
| ice hockey | Handicap 1:0 | Away level | 2.20-3.99 | 619 | +6.0pp | +3.1 | +2.8pp / +6.2pp | +6.6% | +1.7pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,636 | -1.4pp | -3.1 | -0.9pp / -2.1pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,636 | +1.4pp | +3.1 | +0.9pp / +2.1pp | -5.1% | +1.2pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,355 | +2.3pp | +3.1 | +2.4pp / +2.1pp | -5.0% | +1.7pp |
| ice hockey | Asian Handicap -0.5 | Away receiving | 1.30-1.59 | 264 | +8.3pp | +3.0 | +11.7pp / +7.8pp | +8.3% | +1.2pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 132,647 | 3,660 | -0.004 | 0.022 | -0.2 | 0.000 |
| basketball | 93,087 | 1,421 | +0.082 | 0.048 | +1.7 | 0.000 |
| ice hockey | 23,823 | 1,011 | +0.030 | 0.083 | +0.4 | 0.000 |
| american football | 3,503 | 161 | -0.052 | 0.186 | -0.3 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 764 | 414 | -0.125 | 0.148 | -0.8 | 0.000 |
| cricket | 203 | 103 | +0.344 | 0.408 | +0.8 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 34,996 | 5,667 | +0.7pp | +1.2 | -7.4% |
| all sports | form 15pp+ below price | 33,147 | 5,541 | -0.9pp | -1.4 | -8.5% |
| all sports | form 5-15pp above | 56,269 | 6,334 | +0.5pp | +1.3 | -6.9% |
| all sports | form 5-15pp below | 55,775 | 6,364 | -0.3pp | -0.8 | -8.1% |
| all sports | form within 5pp | 76,058 | 6,089 | +0.0pp | +0.5 | -7.4% |
| american football | form 15pp+ above price | 449 | 122 | +0.7pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 452 | 123 | -1.1pp | -0.2 | -8.5% |
| american football | form 5-15pp above | 743 | 154 | -2.2pp | -0.7 | -11.5% |
| american football | form 5-15pp below | 748 | 154 | +2.4pp | +0.8 | -2.6% |
| american football | form within 5pp | 1,111 | 143 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 12,440 | 1,273 | +1.9pp | +1.5 | -4.3% |
| basketball | form 15pp+ below price | 12,670 | 1,278 | -1.8pp | -1.5 | -10.9% |
| basketball | form 5-15pp above | 20,427 | 1,395 | +1.6pp | +1.8 | -4.3% |
| basketball | form 5-15pp below | 20,442 | 1,395 | -1.6pp | -1.8 | -10.3% |
| basketball | form within 5pp | 27,108 | 1,323 | -0.0pp | -0.6 | -6.9% |
| cricket | form 5-15pp above | 37 | 37 | +2.9pp | +0.4 | -6.3% |
| cricket | form 5-15pp below | 46 | 46 | -4.9pp | -0.7 | -17.6% |
| cricket | form within 5pp | 75 | 43 | -0.7pp | -0.3 | -9.3% |
| football | form 15pp+ above price | 19,501 | 3,426 | +0.1pp | +0.1 | -9.5% |
| football | form 15pp+ below price | 17,458 | 3,244 | -0.4pp | -0.5 | -7.3% |
| football | form 5-15pp above | 28,741 | 3,566 | -0.0pp | -0.1 | -8.5% |
| football | form 5-15pp below | 28,330 | 3,574 | +0.4pp | +1.0 | -7.0% |
| football | form within 5pp | 38,617 | 3,482 | +0.1pp | +0.9 | -7.8% |
| ice hockey | form 15pp+ above price | 1,889 | 664 | +1.1pp | +0.6 | -4.7% |
| ice hockey | form 15pp+ below price | 1,972 | 676 | -1.2pp | -0.6 | -7.6% |
| ice hockey | form 5-15pp above | 5,776 | 961 | -0.1pp | -0.1 | -7.3% |
| ice hockey | form 5-15pp below | 5,690 | 962 | +0.4pp | +0.4 | -5.9% |
| ice hockey | form within 5pp | 8,496 | 918 | -0.0pp | -0.0 | -6.9% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 93 | 93 | -2.1pp | -0.5 | -18.0% |
| volleyball | form 15pp+ below price | 130 | 130 | +4.1pp | +1.2 | +0.6% |
| volleyball | form 5-15pp above | 148 | 148 | +2.7pp | +0.7 | -5.4% |
| volleyball | form 5-15pp below | 161 | 161 | -0.6pp | -0.2 | -7.6% |
| volleyball | form within 5pp | 232 | 121 | -0.3pp | -0.5 | -5.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
