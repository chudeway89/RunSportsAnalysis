# What the engine has learned (auto, 2026-12-26 02:14 UTC)

Rebuilt every night by `engine/learn.py` from **5,394,289 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-26). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (18 of 1354 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,071 | -0.6pp | -4.6 | -0.7pp / -0.3pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,738 | +1.6pp | +4.5 | +1.9pp / +0.8pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,804 | +1.8pp | +4.3 | +1.4pp / +2.6pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,186 | -3.8pp | -4.1 | -4.9pp / -1.6pp | -43.1% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,895 | +2.4pp | +3.9 | +2.4pp / +2.3pp | -4.2% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,148 | -4.0pp | -3.9 | -3.7pp / -4.8pp | -10.6% | -2.4pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,546 | +3.6pp | +3.8 | +3.4pp / +3.9pp | -0.2% | +2.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,574 | +2.4pp | +3.7 | +2.7pp / +1.9pp | -4.5% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,455 | -1.5pp | -3.6 | -1.1pp / -2.3pp | -34.1% | -1.2pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.1pp | +4.5% | +1.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,058 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.0% | -0.3pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,829 | +1.6pp | +3.1 | +1.1pp / +2.7pp | -8.8% | +1.3pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 803 | +5.4pp | +3.1 | +5.3pp / +5.7pp | +2.2% | +1.9pp |
| football | GG/NG | Yes | 2.20-3.99 | 824 | +5.3pp | +3.1 | +5.7pp / +4.5pp | +1.5% | +1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,888 | -1.4pp | -3.1 | -0.9pp / -2.3pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,888 | +1.4pp | +3.1 | +0.9pp / +2.3pp | -5.1% | +1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,861 | -0.7pp | -3.1 | -0.6pp / -1.1pp | -38.8% | -0.6pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,177 | -3.2pp | -3.0 | -3.2pp / -3.2pp | -12.8% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 141,771 | 3,913 | -0.015 | 0.022 | -0.7 | 0.000 |
| basketball | 121,690 | 1,844 | +0.090 | 0.042 | +2.1 | 0.000 |
| ice hockey | 28,908 | 1,212 | +0.096 | 0.075 | +1.3 | 0.000 |
| american football | 3,943 | 177 | -0.040 | 0.172 | -0.2 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 903 | 486 | -0.010 | 0.141 | -0.1 | 0.000 |
| cricket | 237 | 122 | +0.253 | 0.356 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 40,533 | 6,428 | +0.9pp | +1.7 | -6.8% |
| all sports | form 15pp+ below price | 38,567 | 6,295 | -1.1pp | -1.9 | -8.7% |
| all sports | form 5-15pp above | 65,730 | 7,251 | +0.4pp | +1.1 | -6.9% |
| all sports | form 5-15pp below | 65,155 | 7,282 | -0.2pp | -0.6 | -7.8% |
| all sports | form within 5pp | 89,709 | 6,957 | +0.0pp | +0.4 | -7.4% |
| american football | form 15pp+ above price | 529 | 135 | +0.8pp | +0.2 | -5.7% |
| american football | form 15pp+ below price | 534 | 136 | -1.2pp | -0.3 | -8.7% |
| american football | form 5-15pp above | 818 | 170 | -1.8pp | -0.6 | -10.6% |
| american football | form 5-15pp below | 823 | 170 | +1.9pp | +0.6 | -3.6% |
| american football | form within 5pp | 1,239 | 156 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 15,994 | 1,628 | +2.3pp | +2.1 | -3.0% |
| basketball | form 15pp+ below price | 16,297 | 1,634 | -2.3pp | -2.1 | -11.5% |
| basketball | form 5-15pp above | 26,600 | 1,809 | +0.9pp | +1.2 | -5.4% |
| basketball | form 5-15pp below | 26,607 | 1,811 | -0.9pp | -1.2 | -9.0% |
| basketball | form within 5pp | 36,192 | 1,723 | -0.0pp | -0.7 | -7.0% |
| cricket | form 15pp+ below price | 32 | 32 | +5.2pp | +0.7 | +5.3% |
| cricket | form 5-15pp above | 42 | 42 | +4.2pp | +0.6 | -1.3% |
| cricket | form 5-15pp below | 52 | 52 | -7.3pp | -1.1 | -21.5% |
| cricket | form within 5pp | 86 | 49 | -0.1pp | -0.1 | -7.6% |
| football | form 15pp+ above price | 20,941 | 3,660 | -0.2pp | -0.4 | -10.1% |
| football | form 15pp+ below price | 18,693 | 3,465 | -0.1pp | -0.1 | -6.6% |
| football | form 5-15pp above | 30,706 | 3,816 | -0.1pp | -0.1 | -8.5% |
| football | form 5-15pp below | 30,254 | 3,823 | +0.4pp | +1.0 | -6.9% |
| football | form within 5pp | 41,177 | 3,725 | +0.1pp | +0.8 | -7.9% |
| ice hockey | form 15pp+ above price | 2,329 | 800 | +2.4pp | +1.4 | -2.1% |
| ice hockey | form 15pp+ below price | 2,417 | 809 | -2.4pp | -1.4 | -9.8% |
| ice hockey | form 5-15pp above | 6,977 | 1,155 | +0.7pp | +0.7 | -5.5% |
| ice hockey | form 5-15pp below | 6,859 | 1,156 | -0.5pp | -0.5 | -7.5% |
| ice hockey | form within 5pp | 10,326 | 1,104 | +0.0pp | +0.4 | -7.3% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 109 | 109 | +0.6pp | +0.1 | -11.0% |
| volleyball | form 15pp+ below price | 150 | 150 | +1.6pp | +0.5 | -3.3% |
| volleyball | form 5-15pp above | 182 | 182 | +2.9pp | +0.8 | -6.6% |
| volleyball | form 5-15pp below | 194 | 194 | -1.6pp | -0.5 | -9.8% |
| volleyball | form within 5pp | 268 | 140 | -0.2pp | -0.4 | -5.7% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
