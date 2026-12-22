# What the engine has learned (auto, 2026-12-22 18:17 UTC)

Rebuilt every night by `engine/learn.py` from **5,302,804 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-22). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (19 of 1328 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,987 | -0.6pp | -4.8 | -0.7pp / -0.4pp | -23.5% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,659 | +1.6pp | +4.6 | +1.8pp / +1.2pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,724 | +1.8pp | +4.3 | +1.4pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,164 | -3.9pp | -4.2 | -5.0pp / -1.8pp | -43.4% | -1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,139 | -4.0pp | -3.9 | -3.7pp / -4.7pp | -10.6% | -2.4pp |
| football | Winning Margin | other | 2.20-3.99 | 3,838 | +2.4pp | +3.8 | +2.7pp / +1.5pp | -4.2% | +1.7pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,513 | +2.5pp | +3.8 | +2.7pp / +1.9pp | -4.3% | +1.9pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,532 | +3.6pp | +3.7 | +3.5pp / +3.8pp | -0.2% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,382 | -1.5pp | -3.6 | -1.2pp / -2.2pp | -34.0% | -1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,777 | -0.8pp | -3.4 | -0.5pp / -1.4pp | -40.2% | -0.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,974 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.5% | -0.4pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,772 | +1.7pp | +3.3 | +1.2pp / +2.8pp | -8.4% | +1.4pp |
| football | Away Team Total Corners | Under | 4.00+ | 941 | +4.4pp | +3.3 | +2.6pp / +8.1pp | +4.6% | +1.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 795 | +5.7pp | +3.2 | +5.4pp / +6.3pp | +2.4% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 773 | +5.8pp | +3.2 | +5.1pp / +7.1pp | +3.0% | +2.0pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,730 | -1.4pp | -3.1 | -0.9pp / -2.5pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,730 | +1.4pp | +3.1 | +0.9pp / +2.5pp | -5.1% | +1.2pp |
| football | GG/NG | No | 1.30-1.59 | 1,008 | -4.7pp | -3.0 | -4.1pp / -5.8pp | -14.4% | -1.9pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 6,787 | +0.0pp | +3.0 | +0.0pp / +0.1pp | -35.3% | +0.0pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 136,090 | 3,755 | -0.008 | 0.022 | -0.4 | 0.000 |
| basketball | 99,941 | 1,532 | +0.099 | 0.046 | +2.1 | 0.000 |
| ice hockey | 25,023 | 1,061 | +0.065 | 0.081 | +0.8 | 0.000 |
| american football | 3,595 | 165 | -0.031 | 0.183 | -0.2 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 805 | 435 | -0.089 | 0.147 | -0.6 | 0.000 |
| cricket | 221 | 113 | +0.165 | 0.360 | +0.5 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 36,492 | 5,892 | +0.9pp | +1.5 | -7.0% |
| all sports | form 15pp+ below price | 34,612 | 5,766 | -1.1pp | -1.8 | -8.8% |
| all sports | form 5-15pp above | 58,853 | 6,609 | +0.5pp | +1.4 | -6.8% |
| all sports | form 5-15pp below | 58,326 | 6,636 | -0.3pp | -0.9 | -8.2% |
| all sports | form within 5pp | 79,634 | 6,344 | +0.0pp | +0.5 | -7.4% |
| american football | form 15pp+ above price | 479 | 126 | +1.4pp | +0.3 | -4.2% |
| american football | form 15pp+ below price | 484 | 127 | -1.8pp | -0.4 | -9.7% |
| american football | form 5-15pp above | 752 | 158 | -2.3pp | -0.7 | -11.6% |
| american football | form 5-15pp below | 757 | 158 | +2.4pp | +0.8 | -2.6% |
| american football | form within 5pp | 1,123 | 146 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 13,334 | 1,367 | +2.3pp | +1.9 | -3.1% |
| basketball | form 15pp+ below price | 13,580 | 1,373 | -2.3pp | -1.9 | -11.6% |
| basketball | form 5-15pp above | 21,897 | 1,504 | +1.5pp | +1.9 | -4.4% |
| basketball | form 5-15pp below | 21,903 | 1,504 | -1.5pp | -1.8 | -10.3% |
| basketball | form within 5pp | 29,227 | 1,428 | -0.0pp | -0.4 | -7.0% |
| cricket | form 15pp+ below price | 30 | 30 | +7.5pp | +0.9 | +8.3% |
| cricket | form 5-15pp above | 41 | 41 | +2.8pp | +0.4 | -4.6% |
| cricket | form 5-15pp below | 49 | 49 | -6.0pp | -0.9 | -19.2% |
| cricket | form within 5pp | 77 | 44 | -0.7pp | -0.3 | -9.7% |
| football | form 15pp+ above price | 19,981 | 3,513 | -0.0pp | -0.0 | -9.8% |
| football | form 15pp+ below price | 17,881 | 3,326 | -0.3pp | -0.4 | -7.1% |
| football | form 5-15pp above | 29,509 | 3,660 | -0.1pp | -0.2 | -8.5% |
| football | form 5-15pp below | 29,081 | 3,668 | +0.4pp | +1.1 | -6.9% |
| football | form within 5pp | 39,638 | 3,576 | +0.1pp | +0.7 | -7.9% |
| ice hockey | form 15pp+ above price | 1,972 | 695 | +1.6pp | +0.8 | -3.9% |
| ice hockey | form 15pp+ below price | 2,059 | 707 | -1.7pp | -0.9 | -8.7% |
| ice hockey | form 5-15pp above | 6,089 | 1,009 | +0.4pp | +0.4 | -6.2% |
| ice hockey | form 5-15pp below | 5,999 | 1,010 | -0.1pp | -0.1 | -6.8% |
| ice hockey | form within 5pp | 8,904 | 962 | +0.0pp | +0.4 | -6.9% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 96 | 96 | -0.3pp | -0.1 | -13.8% |
| volleyball | form 15pp+ below price | 134 | 134 | +2.9pp | +0.8 | -1.5% |
| volleyball | form 5-15pp above | 160 | 160 | +1.9pp | +0.5 | -7.9% |
| volleyball | form 5-15pp below | 171 | 171 | -0.0pp | -0.0 | -7.0% |
| volleyball | form within 5pp | 244 | 128 | -0.2pp | -0.4 | -5.3% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
