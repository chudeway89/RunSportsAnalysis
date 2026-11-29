# What the engine has learned (auto, 2026-11-29 19:19 UTC)

Rebuilt every night by `engine/learn.py` from **4,977,066 settled outcomes** on every market of every fixture (2026-10-12 to 2026-11-29). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (17 of 1271 slices; chance alone would give about 3.4)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,561 | -0.6pp | -4.6 | -0.6pp / -0.6pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,246 | +1.6pp | +4.4 | +1.7pp / +1.5pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,324 | +1.8pp | +4.3 | +1.2pp / +2.5pp | -1.3% | +1.5pp |
| football | Winning Margin | other | 2.20-3.99 | 3,575 | +2.5pp | +4.0 | +2.5pp / +2.6pp | -3.5% | +1.8pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,091 | -3.8pp | -3.9 | -3.5pp / -4.1pp | -43.6% | -1.6pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,296 | +2.5pp | +3.7 | +2.8pp / +2.2pp | -4.4% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,000 | -1.5pp | -3.6 | -0.8pp / -2.3pp | -34.3% | -1.2pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 1,999 | -3.9pp | -3.6 | -3.4pp / -4.4pp | -10.3% | -2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,375 | -0.9pp | -3.6 | -0.5pp / -1.3pp | -41.1% | -0.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,366 | +3.4pp | +3.4 | +3.4pp / +3.3pp | -0.4% | +2.1pp |
| football | GG/NG | Yes | 2.20-3.99 | 740 | +6.1pp | +3.3 | +3.9pp / +8.1pp | +3.3% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 726 | +6.1pp | +3.3 | +4.5pp / +7.7pp | +3.8% | +2.0pp |
| football | Handicap 0:5 | Away level | <1.30 | 177 | +4.4pp | +3.3 | +0.6pp / +7.2pp | +2.1% | +0.5pp |
| football | GG/NG | No | 2.20-3.99 | 3,098 | +2.8pp | +3.2 | +1.9pp / +3.6pp | -3.7% | +1.9pp |
| football | 1st Half - Handicap | Home level | 4.00+ | 6,801 | -0.9pp | -3.1 | -0.2pp / -1.7pp | -28.4% | -0.8pp |
| football | GG/NG | No | 1.30-1.59 | 933 | -5.0pp | -3.1 | -1.8pp / -8.0pp | -14.9% | -1.9pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,460 | +1.6pp | +3.0 | +0.7pp / +2.5pp | -8.7% | +1.3pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 109,407 | 3,050 | +0.013 | 0.025 | +0.5 | 0.000 |
| basketball | 72,586 | 1,104 | +0.043 | 0.054 | +0.8 | 0.000 |
| ice hockey | 18,561 | 779 | +0.024 | 0.096 | +0.2 | 0.000 |
| american football | 3,258 | 150 | -0.131 | 0.198 | -0.7 | 0.000 |
| volleyball | 597 | 322 | -0.182 | 0.172 | -1.1 | 0.000 |
| cricket | 161 | 81 | -0.146 | 0.413 | -0.3 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 27,700 | 4,624 | +0.6pp | +0.9 | -7.7% |
| all sports | form 15pp+ below price | 26,086 | 4,493 | -0.8pp | -1.1 | -8.2% |
| all sports | form 5-15pp above | 45,597 | 5,165 | +0.4pp | +0.9 | -7.1% |
| all sports | form 5-15pp below | 45,182 | 5,183 | -0.2pp | -0.5 | -7.8% |
| all sports | form within 5pp | 62,097 | 4,968 | -0.0pp | -0.3 | -7.6% |
| american football | form 15pp+ above price | 400 | 112 | -1.5pp | -0.3 | -10.2% |
| american football | form 15pp+ below price | 403 | 113 | +1.1pp | +0.2 | -4.8% |
| american football | form 5-15pp above | 694 | 143 | -2.4pp | -0.7 | -11.8% |
| american football | form 5-15pp below | 698 | 143 | +2.5pp | +0.8 | -2.4% |
| american football | form within 5pp | 1,063 | 136 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 9,507 | 986 | +0.7pp | +0.5 | -6.6% |
| basketball | form 15pp+ below price | 9,709 | 990 | -0.7pp | -0.5 | -8.6% |
| basketball | form 5-15pp above | 15,990 | 1,083 | +1.3pp | +1.3 | -5.1% |
| basketball | form 5-15pp below | 15,995 | 1,082 | -1.2pp | -1.3 | -9.7% |
| basketball | form within 5pp | 21,385 | 1,026 | -0.0pp | -0.2 | -7.1% |
| cricket | form 5-15pp above | 32 | 32 | -1.1pp | -0.1 | -15.4% |
| cricket | form 5-15pp below | 38 | 38 | -2.1pp | -0.3 | -14.1% |
| cricket | form within 5pp | 53 | 30 | +1.2pp | +0.5 | -5.6% |
| football | form 15pp+ above price | 15,682 | 2,851 | +0.6pp | +0.9 | -8.6% |
| football | form 15pp+ below price | 13,926 | 2,682 | -1.0pp | -1.2 | -8.3% |
| football | form 5-15pp above | 23,875 | 2,980 | +0.1pp | +0.2 | -8.2% |
| football | form 5-15pp below | 23,549 | 2,983 | +0.3pp | +0.6 | -7.2% |
| football | form within 5pp | 32,375 | 2,912 | +0.0pp | +0.1 | -7.9% |
| ice hockey | form 15pp+ above price | 1,459 | 521 | +1.5pp | +0.7 | -4.0% |
| ice hockey | form 15pp+ below price | 1,523 | 528 | -1.6pp | -0.7 | -8.5% |
| ice hockey | form 5-15pp above | 4,509 | 745 | -0.3pp | -0.3 | -7.6% |
| ice hockey | form 5-15pp below | 4,432 | 746 | +0.6pp | +0.5 | -5.4% |
| ice hockey | form within 5pp | 6,638 | 710 | -0.2pp | -1.2 | -7.6% |
| rugby | form 15pp+ above price | 543 | 49 | -1.3pp | -0.3 | -8.0% |
| rugby | form 15pp+ below price | 387 | 47 | +2.9pp | +0.4 | +1.9% |
| rugby | form 5-15pp above | 350 | 43 | +1.0pp | +0.2 | -5.4% |
| rugby | form 5-15pp below | 314 | 43 | -2.9pp | -0.6 | -14.2% |
| rugby | form within 5pp | 350 | 38 | -0.1pp | -0.1 | -6.0% |
| volleyball | form 15pp+ above price | 71 | 71 | -1.9pp | -0.4 | -15.9% |
| volleyball | form 15pp+ below price | 97 | 97 | +3.9pp | +0.9 | +0.4% |
| volleyball | form 5-15pp above | 114 | 114 | -1.6pp | -0.4 | -14.8% |
| volleyball | form 5-15pp below | 124 | 124 | +2.2pp | +0.5 | -2.1% |
| volleyball | form within 5pp | 191 | 99 | +0.1pp | +0.2 | -4.7% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 6,859 | 451 | +0.3pp | +0.8 | -6.6% |
| researched, not vetoed: same markets | 97,849 | 5,072 | -0.1pp | -0.5 | -6.3% |
| research picks | 2,183 | 1,801 | -0.2pp | -0.2 | -4.5% |
