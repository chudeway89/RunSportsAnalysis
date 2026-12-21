# What the engine has learned (auto, 2026-12-21 20:24 UTC)

Rebuilt every night by `engine/learn.py` from **5,278,001 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-21). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (22 of 1321 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,961 | -0.6pp | -4.8 | -0.7pp / -0.5pp | -23.4% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,633 | +1.6pp | +4.6 | +1.8pp / +1.3pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,699 | +1.8pp | +4.3 | +1.4pp / +2.6pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,161 | -3.9pp | -4.1 | -4.9pp / -1.9pp | -43.3% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,822 | +2.4pp | +3.8 | +2.6pp / +1.8pp | -4.3% | +1.7pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,498 | +2.4pp | +3.7 | +2.6pp / +2.0pp | -4.4% | +1.8pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,132 | -3.9pp | -3.7 | -3.7pp / -4.3pp | -10.3% | -2.3pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,358 | -1.5pp | -3.7 | -1.1pp / -2.4pp | -34.2% | -1.2pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,522 | +3.5pp | +3.6 | +3.4pp / +3.6pp | -0.5% | +2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,751 | -0.8pp | -3.4 | -0.5pp / -1.4pp | -40.5% | -0.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 793 | +5.8pp | +3.3 | +5.3pp / +6.8pp | +2.7% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 771 | +5.9pp | +3.3 | +4.9pp / +7.7pp | +3.3% | +2.0pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,948 | -0.4pp | -3.3 | -0.4pp / -0.5pp | -28.5% | -0.4pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,751 | +1.7pp | +3.2 | +1.2pp / +2.7pp | -8.4% | +1.3pp |
| football | Away Team Total Corners | Under | 4.00+ | 939 | +4.3pp | +3.2 | +2.6pp / +7.9pp | +4.4% | +1.7pp |
| football | GG/NG | No | 1.30-1.59 | 1,005 | -4.8pp | -3.1 | -4.2pp / -6.0pp | -14.6% | -1.9pp |
| ice hockey | Asian Handicap -0.5 | Away receiving | 1.30-1.59 | 269 | +8.3pp | +3.1 | +14.1pp / +6.0pp | +8.4% | +1.3pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,683 | -1.3pp | -3.0 | -0.8pp / -2.4pp | -9.7% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,683 | +1.3pp | +3.0 | +0.8pp / +2.4pp | -5.2% | +1.2pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 6,761 | +0.0pp | +3.0 | +0.0pp / +0.1pp | -35.4% | +0.0pp |
| ice hockey | Handicap 1:0 | Away level | 2.20-3.99 | 628 | +5.7pp | +3.0 | +8.3pp / +4.8pp | +6.1% | +1.7pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,371 | +2.3pp | +3.0 | +2.1pp / +2.6pp | -5.1% | +1.7pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 134,282 | 3,708 | -0.006 | 0.022 | -0.3 | 0.000 |
| basketball | 95,090 | 1,454 | +0.088 | 0.047 | +1.9 | 0.000 |
| ice hockey | 24,571 | 1,043 | +0.046 | 0.082 | +0.6 | 0.000 |
| american football | 3,551 | 163 | -0.061 | 0.182 | -0.3 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 780 | 422 | -0.130 | 0.148 | -0.9 | 0.000 |
| cricket | 216 | 110 | +0.240 | 0.368 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 35,465 | 5,761 | +0.7pp | +1.3 | -7.4% |
| all sports | form 15pp+ below price | 33,593 | 5,635 | -0.9pp | -1.5 | -8.6% |
| all sports | form 5-15pp above | 57,313 | 6,454 | +0.6pp | +1.5 | -6.7% |
| all sports | form 5-15pp below | 56,818 | 6,483 | -0.4pp | -1.0 | -8.2% |
| all sports | form within 5pp | 77,519 | 6,198 | +0.0pp | +0.3 | -7.4% |
| american football | form 15pp+ above price | 464 | 124 | +0.7pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 467 | 125 | -1.0pp | -0.2 | -8.3% |
| american football | form 5-15pp above | 749 | 156 | -2.4pp | -0.8 | -11.7% |
| american football | form 5-15pp below | 754 | 156 | +2.5pp | +0.8 | -2.4% |
| american football | form within 5pp | 1,117 | 144 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 12,615 | 1,298 | +2.0pp | +1.6 | -4.1% |
| basketball | form 15pp+ below price | 12,848 | 1,303 | -2.0pp | -1.6 | -11.2% |
| basketball | form 5-15pp above | 20,892 | 1,428 | +1.7pp | +2.0 | -4.0% |
| basketball | form 5-15pp below | 20,908 | 1,428 | -1.7pp | -2.0 | -10.6% |
| basketball | form within 5pp | 27,827 | 1,353 | -0.0pp | -0.6 | -6.9% |
| cricket | form 5-15pp above | 39 | 39 | +5.7pp | +0.8 | +0.3% |
| cricket | form 5-15pp below | 48 | 48 | -7.1pp | -1.0 | -21.0% |
| cricket | form within 5pp | 77 | 44 | -0.7pp | -0.3 | -9.7% |
| football | form 15pp+ above price | 19,725 | 3,469 | +0.0pp | +0.1 | -9.6% |
| football | form 15pp+ below price | 17,654 | 3,287 | -0.3pp | -0.5 | -7.1% |
| football | form 5-15pp above | 29,112 | 3,613 | -0.0pp | -0.1 | -8.5% |
| football | form 5-15pp below | 28,700 | 3,621 | +0.4pp | +1.0 | -7.0% |
| football | form within 5pp | 39,091 | 3,529 | +0.1pp | +0.6 | -7.8% |
| ice hockey | form 15pp+ above price | 1,940 | 684 | +1.2pp | +0.6 | -4.7% |
| ice hockey | form 15pp+ below price | 2,024 | 695 | -1.3pp | -0.7 | -8.0% |
| ice hockey | form 5-15pp above | 5,971 | 992 | +0.2pp | +0.2 | -6.7% |
| ice hockey | form 5-15pp below | 5,885 | 993 | +0.1pp | +0.1 | -6.4% |
| ice hockey | form within 5pp | 8,751 | 945 | +0.0pp | +0.2 | -7.0% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 94 | 94 | -1.6pp | -0.3 | -16.9% |
| volleyball | form 15pp+ below price | 131 | 131 | +3.7pp | +1.0 | -0.1% |
| volleyball | form 5-15pp above | 153 | 153 | +1.8pp | +0.5 | -7.3% |
| volleyball | form 5-15pp below | 165 | 165 | -0.2pp | -0.0 | -6.9% |
| volleyball | form within 5pp | 237 | 124 | -0.0pp | -0.1 | -5.0% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
