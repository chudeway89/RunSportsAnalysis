# What the engine has learned (auto, 2026-11-29 02:55 UTC)

Rebuilt every night by `engine/learn.py` from **4,816,656 settled outcomes** on every market of every fixture (2026-10-12 to 2026-11-29). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (18 of 1261 slices; chance alone would give about 3.4)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,358 | -0.6pp | -4.5 | -0.6pp / -0.6pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,055 | +1.6pp | +4.4 | +1.7pp / +1.5pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,127 | +1.8pp | +4.1 | +1.2pp / +2.4pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,064 | -3.9pp | -4.0 | -3.5pp / -4.2pp | -43.7% | -1.6pp |
| football | Winning Margin | other | 2.20-3.99 | 3,477 | +2.5pp | +3.8 | +2.5pp / +2.4pp | -3.7% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 1,934 | -4.0pp | -3.6 | -3.4pp / -4.6pp | -10.4% | -2.2pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,290 | +3.5pp | +3.5 | +3.4pp / +3.7pp | +0.1% | +2.1pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,140 | +2.4pp | +3.5 | +2.8pp / +2.0pp | -4.7% | +1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 5,808 | -1.5pp | -3.4 | -0.8pp / -2.3pp | -34.0% | -1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,176 | -0.8pp | -3.3 | -0.5pp / -1.2pp | -40.6% | -0.7pp |
| football | GG/NG | No | 2.20-3.99 | 2,996 | +2.9pp | +3.2 | +1.9pp / +3.8pp | -3.6% | +1.9pp |
| football | Handicap 0:5 | Away level | <1.30 | 175 | +4.4pp | +3.2 | +0.6pp / +7.2pp | +2.0% | +0.5pp |
| football | GG/NG | Yes | 2.20-3.99 | 719 | +6.0pp | +3.2 | +3.9pp / +8.1pp | +3.0% | +1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 705 | +5.8pp | +3.1 | +4.5pp / +7.2pp | +3.2% | +1.9pp |
| football | 1st Half - Handicap | Home level | 4.00+ | 6,585 | -0.9pp | -3.1 | -0.2pp / -1.7pp | -28.3% | -0.8pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,278 | +1.7pp | +3.1 | +0.7pp / +2.7pp | -8.3% | +1.3pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 1,954 | -3.4pp | -3.0 | -2.6pp / -4.1pp | -13.1% | -1.9pp |
| football | Teams to Score | Both teams | 1.30-1.59 | 3,378 | -2.5pp | -3.0 | -1.5pp / -3.5pp | -11.5% | -1.8pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 94,395 | 2,608 | +0.011 | 0.026 | +0.4 | 0.000 |
| basketball | 67,957 | 1,025 | +0.040 | 0.057 | +0.7 | 0.000 |
| ice hockey | 16,431 | 689 | +0.051 | 0.102 | +0.5 | 0.000 |
| american football | 3,031 | 137 | -0.128 | 0.203 | -0.6 | 0.000 |
| volleyball | 514 | 279 | -0.181 | 0.184 | -1.0 | 0.000 |
| cricket | 145 | 73 | -0.043 | 0.438 | -0.1 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 24,653 | 4,055 | +0.6pp | +0.9 | -7.5% |
| all sports | form 15pp+ below price | 23,284 | 3,947 | -0.8pp | -1.0 | -8.2% |
| all sports | form 5-15pp above | 40,539 | 4,528 | +0.2pp | +0.5 | -7.4% |
| all sports | form 5-15pp below | 40,159 | 4,545 | -0.1pp | -0.2 | -7.6% |
| all sports | form within 5pp | 55,519 | 4,371 | -0.0pp | -0.8 | -7.6% |
| american football | form 15pp+ above price | 383 | 102 | -0.8pp | -0.2 | -9.1% |
| american football | form 15pp+ below price | 386 | 103 | +0.4pp | +0.1 | -6.1% |
| american football | form 5-15pp above | 644 | 130 | -3.3pp | -1.0 | -13.6% |
| american football | form 5-15pp below | 647 | 130 | +3.4pp | +1.0 | -0.8% |
| american football | form within 5pp | 971 | 125 | -0.1pp | -1.0 | -7.6% |
| basketball | form 15pp+ above price | 8,917 | 915 | +0.7pp | +0.5 | -6.5% |
| basketball | form 15pp+ below price | 9,101 | 919 | -0.7pp | -0.5 | -8.7% |
| basketball | form 5-15pp above | 14,951 | 1,004 | +1.0pp | +0.9 | -5.7% |
| basketball | form 5-15pp below | 14,950 | 1,003 | -1.0pp | -1.0 | -9.2% |
| basketball | form within 5pp | 20,038 | 951 | -0.0pp | -0.4 | -7.0% |
| cricket | form 5-15pp below | 35 | 35 | -6.4pp | -0.8 | -22.8% |
| football | form 15pp+ above price | 13,503 | 2,447 | +0.6pp | +0.9 | -8.4% |
| football | form 15pp+ below price | 11,990 | 2,302 | -0.9pp | -1.1 | -8.3% |
| football | form 5-15pp above | 20,548 | 2,553 | -0.0pp | -0.0 | -8.3% |
| football | form 5-15pp below | 20,246 | 2,555 | +0.3pp | +0.6 | -7.1% |
| football | form within 5pp | 28,108 | 2,506 | -0.0pp | -0.5 | -7.9% |
| ice hockey | form 15pp+ above price | 1,293 | 463 | +2.1pp | +0.9 | -2.7% |
| ice hockey | form 15pp+ below price | 1,349 | 469 | -2.2pp | -0.9 | -9.6% |
| ice hockey | form 5-15pp above | 3,968 | 658 | -0.2pp | -0.2 | -7.3% |
| ice hockey | form 5-15pp below | 3,903 | 660 | +0.6pp | +0.5 | -5.4% |
| ice hockey | form within 5pp | 5,918 | 627 | -0.1pp | -0.9 | -7.9% |
| rugby | form 15pp+ above price | 464 | 39 | -2.9pp | -0.6 | -10.8% |
| rugby | form 15pp+ below price | 337 | 38 | +5.8pp | +0.8 | +7.3% |
| rugby | form 5-15pp above | 270 | 33 | -2.8pp | -0.6 | -12.0% |
| rugby | form 5-15pp below | 241 | 33 | +0.9pp | +0.2 | -6.6% |
| volleyball | form 15pp+ above price | 59 | 59 | -3.1pp | -0.5 | -20.1% |
| volleyball | form 15pp+ below price | 84 | 84 | +4.8pp | +1.1 | +1.9% |
| volleyball | form 5-15pp above | 96 | 96 | -0.5pp | -0.1 | -11.4% |
| volleyball | form 5-15pp below | 105 | 105 | +1.1pp | +0.3 | -3.4% |
| volleyball | form within 5pp | 170 | 88 | +0.0pp | +0.1 | -4.1% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 6,277 | 404 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 90,029 | 4,573 | -0.1pp | -0.4 | -6.3% |
| research picks | 2,008 | 1,645 | -0.4pp | -0.4 | -4.8% |
