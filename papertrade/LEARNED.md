# What the engine has learned (auto, 2026-12-26 17:11 UTC)

Rebuilt every night by `engine/learn.py` from **5,464,926 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-26). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (20 of 1361 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,173 | -0.6pp | -4.7 | -0.7pp / -0.3pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,839 | +1.6pp | +4.5 | +1.9pp / +0.9pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,906 | +1.7pp | +4.1 | +1.4pp / +2.3pp | -1.5% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,201 | -3.7pp | -4.0 | -4.9pp / -1.4pp | -42.5% | -1.6pp |
| football | Winning Margin | other | 2.20-3.99 | 3,952 | +2.3pp | +3.8 | +2.4pp / +2.1pp | -4.4% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,200 | -3.9pp | -3.8 | -3.7pp / -4.3pp | -10.4% | -2.3pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,604 | +3.5pp | +3.7 | +3.4pp / +3.7pp | -0.3% | +2.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,612 | +2.4pp | +3.7 | +2.7pp / +1.8pp | -4.6% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,554 | -1.4pp | -3.5 | -1.1pp / -2.1pp | -33.7% | -1.2pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,160 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.1% | -0.4pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,209 | -3.4pp | -3.2 | -3.2pp / -3.7pp | -13.1% | -2.0pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,963 | -0.7pp | -3.2 | -0.6pp / -1.1pp | -38.8% | -0.6pp |
| football | Away Team Total Corners | Under | 4.00+ | 960 | +4.2pp | +3.1 | +2.6pp / +7.3pp | +3.5% | +1.6pp |
| football | 1X2 | Away | 1.60-2.19 | 2,030 | +3.4pp | +3.1 | +3.6pp / +3.1pp | +0.5% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 810 | +5.3pp | +3.1 | +5.3pp / +5.3pp | +2.0% | +1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 13,022 | -1.3pp | -3.1 | -0.9pp / -2.3pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 13,022 | +1.3pp | +3.1 | +0.9pp / +2.3pp | -5.2% | +1.2pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,906 | +1.6pp | +3.0 | +1.1pp / +2.5pp | -9.1% | +1.2pp |
| football | GG/NG | Yes | 2.20-3.99 | 831 | +5.2pp | +3.0 | +5.7pp / +4.2pp | +1.2% | +1.9pp |
| football | Handicap 1:0 | Home level | 1.60-2.19 | 2,088 | -3.3pp | -3.0 | -3.3pp / -3.3pp | -14.0% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 147,742 | 4,048 | -0.009 | 0.021 | -0.4 | 0.000 |
| basketball | 125,210 | 1,892 | +0.087 | 0.042 | +2.1 | 0.000 |
| ice hockey | 29,383 | 1,229 | +0.099 | 0.075 | +1.3 | 0.000 |
| american football | 3,969 | 178 | -0.048 | 0.171 | -0.3 | 0.000 |
| rugby | 2,101 | 53 | -0.106 | 0.149 | -0.7 | 0.000 |
| volleyball | 951 | 511 | -0.003 | 0.140 | -0.0 | 0.000 |
| cricket | 241 | 124 | +0.236 | 0.355 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 41,656 | 6,616 | +0.9pp | +1.8 | -6.7% |
| all sports | form 15pp+ below price | 39,634 | 6,480 | -1.2pp | -2.0 | -8.8% |
| all sports | form 5-15pp above | 68,024 | 7,469 | +0.4pp | +1.1 | -6.9% |
| all sports | form 5-15pp below | 67,486 | 7,502 | -0.3pp | -0.7 | -7.9% |
| all sports | form within 5pp | 93,003 | 7,166 | +0.0pp | +0.3 | -7.4% |
| american football | form 15pp+ above price | 529 | 135 | +0.8pp | +0.2 | -5.7% |
| american football | form 15pp+ below price | 534 | 136 | -1.2pp | -0.3 | -8.7% |
| american football | form 5-15pp above | 826 | 171 | -2.1pp | -0.7 | -11.2% |
| american football | form 5-15pp below | 831 | 171 | +2.2pp | +0.8 | -3.0% |
| american football | form within 5pp | 1,249 | 157 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 51 | 36 | -15.6pp | -2.3 | -36.1% |
| baseball | form 5-15pp below | 50 | 35 | +16.9pp | +2.5 | +25.1% |
| basketball | form 15pp+ above price | 16,344 | 1,666 | +2.2pp | +2.1 | -3.1% |
| basketball | form 15pp+ below price | 16,658 | 1,672 | -2.2pp | -2.1 | -11.2% |
| basketball | form 5-15pp above | 27,404 | 1,857 | +0.9pp | +1.2 | -5.5% |
| basketball | form 5-15pp below | 27,408 | 1,859 | -0.9pp | -1.2 | -8.9% |
| basketball | form within 5pp | 37,396 | 1,770 | -0.0pp | -0.7 | -7.0% |
| cricket | form 15pp+ below price | 32 | 32 | +5.2pp | +0.7 | +5.3% |
| cricket | form 5-15pp above | 42 | 42 | +4.2pp | +0.6 | -1.3% |
| cricket | form 5-15pp below | 53 | 53 | -6.4pp | -1.0 | -19.8% |
| cricket | form within 5pp | 89 | 51 | -0.6pp | -0.3 | -7.9% |
| football | form 15pp+ above price | 21,653 | 3,789 | -0.0pp | -0.1 | -9.7% |
| football | form 15pp+ below price | 19,344 | 3,591 | -0.2pp | -0.3 | -6.9% |
| football | form 5-15pp above | 32,051 | 3,950 | -0.0pp | -0.1 | -8.4% |
| football | form 5-15pp below | 31,635 | 3,957 | +0.4pp | +0.9 | -7.1% |
| football | form within 5pp | 43,059 | 3,858 | +0.1pp | +0.7 | -7.8% |
| ice hockey | form 15pp+ above price | 2,370 | 814 | +2.3pp | +1.4 | -2.2% |
| ice hockey | form 15pp+ below price | 2,459 | 823 | -2.4pp | -1.4 | -9.7% |
| ice hockey | form 5-15pp above | 7,087 | 1,172 | +0.8pp | +0.9 | -5.3% |
| ice hockey | form 5-15pp below | 6,968 | 1,173 | -0.6pp | -0.6 | -7.8% |
| ice hockey | form within 5pp | 10,499 | 1,120 | +0.0pp | +0.3 | -7.3% |
| rugby | form 15pp+ above price | 597 | 53 | -3.3pp | -0.7 | -12.3% |
| rugby | form 15pp+ below price | 427 | 51 | +5.3pp | +0.8 | +5.9% |
| rugby | form 5-15pp above | 369 | 47 | +1.2pp | +0.3 | -4.9% |
| rugby | form 5-15pp below | 334 | 47 | -2.9pp | -0.7 | -14.8% |
| rugby | form within 5pp | 374 | 40 | +0.1pp | +0.1 | -6.6% |
| volleyball | form 15pp+ above price | 113 | 113 | +1.0pp | +0.2 | -9.2% |
| volleyball | form 15pp+ below price | 154 | 154 | +1.7pp | +0.5 | -2.9% |
| volleyball | form 5-15pp above | 194 | 194 | +2.9pp | +0.9 | -6.4% |
| volleyball | form 5-15pp below | 207 | 207 | -1.9pp | -0.6 | -10.3% |
| volleyball | form within 5pp | 283 | 148 | -0.5pp | -0.9 | -5.6% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
