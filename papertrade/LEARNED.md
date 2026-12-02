# What the engine has learned (auto, 2026-12-02 08:49 UTC)

Rebuilt every night by `engine/learn.py` from **5,125,007 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-02). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (16 of 1296 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,758 | -0.6pp | -4.7 | -0.6pp / -0.6pp | -23.3% | -0.5pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,508 | +1.9pp | +4.5 | +1.4pp / +2.4pp | -1.3% | +1.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,437 | +1.6pp | +4.5 | +1.7pp / +1.5pp | -9.3% | +1.3pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,122 | -3.9pp | -4.0 | -3.6pp / -4.2pp | -43.5% | -1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,180 | -1.6pp | -3.8 | -1.0pp / -2.2pp | -34.5% | -1.3pp |
| football | Winning Margin | other | 2.20-3.99 | 3,699 | +2.3pp | +3.7 | +2.6pp / +2.1pp | -4.3% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,077 | -3.9pp | -3.7 | -2.9pp / -5.0pp | -10.4% | -2.3pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,401 | +2.4pp | +3.6 | +3.0pp / +1.9pp | -4.6% | +1.8pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,459 | +3.4pp | +3.5 | +3.0pp / +3.9pp | -0.4% | +2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,558 | -0.8pp | -3.5 | -0.5pp / -1.2pp | -40.8% | -0.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 765 | +6.0pp | +3.3 | +4.6pp / +7.3pp | +3.1% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 747 | +5.9pp | +3.3 | +4.9pp / +7.0pp | +3.5% | +2.0pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,745 | -0.4pp | -3.2 | -0.2pp / -0.7pp | -28.3% | -0.4pp |
| football | GG/NG | No | 1.30-1.59 | 964 | -5.0pp | -3.1 | -2.5pp / -7.4pp | -14.8% | -1.9pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,262 | +2.3pp | +3.0 | +2.4pp / +2.2pp | -5.0% | +1.7pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,600 | +1.6pp | +3.0 | +0.4pp / +2.8pp | -8.8% | +1.3pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 121,637 | 3,367 | -0.004 | 0.023 | -0.1 | 0.000 |
| basketball | 82,735 | 1,258 | +0.084 | 0.051 | +1.6 | 0.000 |
| ice hockey | 21,356 | 891 | +0.045 | 0.090 | +0.5 | 0.000 |
| american football | 3,503 | 161 | -0.052 | 0.186 | -0.3 | 0.000 |
| rugby | 2,029 | 50 | -0.095 | 0.154 | -0.6 | 0.000 |
| volleyball | 657 | 355 | -0.069 | 0.169 | -0.4 | 0.000 |
| cricket | 183 | 93 | +0.161 | 0.408 | +0.4 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 31,288 | 5,138 | +0.8pp | +1.3 | -7.3% |
| all sports | form 15pp+ below price | 29,594 | 5,013 | -0.9pp | -1.4 | -8.5% |
| all sports | form 5-15pp above | 51,182 | 5,761 | +0.5pp | +1.3 | -6.8% |
| all sports | form 5-15pp below | 50,740 | 5,783 | -0.3pp | -0.8 | -8.1% |
| all sports | form within 5pp | 69,450 | 5,539 | +0.0pp | +0.2 | -7.4% |
| american football | form 15pp+ above price | 449 | 122 | +0.7pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 452 | 123 | -1.1pp | -0.2 | -8.5% |
| american football | form 5-15pp above | 743 | 154 | -2.2pp | -0.7 | -11.5% |
| american football | form 5-15pp below | 748 | 154 | +2.4pp | +0.8 | -2.6% |
| american football | form within 5pp | 1,111 | 143 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 10,888 | 1,120 | +1.8pp | +1.3 | -4.3% |
| basketball | form 15pp+ below price | 11,115 | 1,124 | -1.7pp | -1.3 | -10.6% |
| basketball | form 5-15pp above | 18,189 | 1,233 | +1.8pp | +1.9 | -3.9% |
| basketball | form 5-15pp below | 18,204 | 1,232 | -1.8pp | -1.9 | -10.7% |
| basketball | form within 5pp | 24,339 | 1,169 | -0.1pp | -0.9 | -6.9% |
| cricket | form 5-15pp above | 33 | 33 | +0.5pp | +0.1 | -12.1% |
| cricket | form 5-15pp below | 42 | 42 | -2.7pp | -0.4 | -13.5% |
| cricket | form within 5pp | 66 | 38 | -0.2pp | -0.1 | -8.3% |
| football | form 15pp+ above price | 17,595 | 3,146 | +0.3pp | +0.4 | -9.2% |
| football | form 15pp+ below price | 15,723 | 2,976 | -0.5pp | -0.7 | -7.6% |
| football | form 5-15pp above | 26,480 | 3,284 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 26,122 | 3,288 | +0.5pp | +1.1 | -6.8% |
| football | form within 5pp | 35,717 | 3,211 | +0.1pp | +0.8 | -7.7% |
| ice hockey | form 15pp+ above price | 1,669 | 589 | +1.4pp | +0.7 | -4.1% |
| ice hockey | form 15pp+ below price | 1,744 | 599 | -1.5pp | -0.7 | -7.9% |
| ice hockey | form 5-15pp above | 5,213 | 855 | +0.0pp | +0.0 | -6.9% |
| ice hockey | form 5-15pp below | 5,129 | 856 | +0.2pp | +0.2 | -6.2% |
| ice hockey | form within 5pp | 7,601 | 815 | -0.0pp | -0.3 | -7.1% |
| rugby | form 15pp+ above price | 572 | 50 | -2.8pp | -0.6 | -11.0% |
| rugby | form 15pp+ below price | 412 | 48 | +4.9pp | +0.7 | +5.3% |
| rugby | form 5-15pp above | 357 | 44 | +0.8pp | +0.2 | -5.6% |
| rugby | form 5-15pp below | 319 | 44 | -2.7pp | -0.6 | -14.3% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 74 | 74 | -0.4pp | -0.1 | -12.3% |
| volleyball | form 15pp+ below price | 104 | 104 | +2.3pp | +0.6 | -1.7% |
| volleyball | form 5-15pp above | 132 | 132 | +2.2pp | +0.5 | -6.2% |
| volleyball | form 5-15pp below | 142 | 142 | -0.9pp | -0.2 | -7.7% |
| volleyball | form within 5pp | 205 | 107 | -0.0pp | -0.1 | -5.4% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,363 | 481 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 107,251 | 5,490 | -0.1pp | -0.8 | -6.3% |
| research picks | 2,338 | 1,931 | +0.0pp | +0.0 | -4.2% |
