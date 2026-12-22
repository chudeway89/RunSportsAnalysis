# What the engine has learned (auto, 2026-12-22 03:10 UTC)

Rebuilt every night by `engine/learn.py` from **5,286,627 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-22). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (22 of 1324 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,969 | -0.6pp | -4.8 | -0.7pp / -0.4pp | -23.4% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,641 | +1.6pp | +4.6 | +1.8pp / +1.2pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,706 | +1.7pp | +4.2 | +1.4pp / +2.4pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,161 | -3.9pp | -4.1 | -5.0pp / -1.6pp | -43.3% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,824 | +2.4pp | +3.8 | +2.7pp / +1.5pp | -4.2% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,136 | -3.9pp | -3.8 | -3.7pp / -4.4pp | -10.4% | -2.3pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,499 | +2.4pp | +3.7 | +2.7pp / +1.8pp | -4.5% | +1.8pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,527 | +3.5pp | +3.7 | +3.5pp / +3.6pp | -0.3% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,365 | -1.5pp | -3.6 | -1.2pp / -2.2pp | -33.9% | -1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,759 | -0.8pp | -3.4 | -0.5pp / -1.4pp | -40.2% | -0.7pp |
| football | GG/NG | Yes | 2.20-3.99 | 793 | +5.8pp | +3.3 | +5.4pp / +6.6pp | +2.7% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 771 | +5.9pp | +3.3 | +5.1pp / +7.4pp | +3.3% | +2.0pp |
| football | Away Team Total Corners | Under | 4.00+ | 941 | +4.4pp | +3.3 | +2.6pp / +8.1pp | +4.6% | +1.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,956 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.5% | -0.4pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,758 | +1.7pp | +3.2 | +1.2pp / +2.7pp | -8.5% | +1.3pp |
| football | GG/NG | No | 1.30-1.59 | 1,005 | -4.8pp | -3.1 | -4.1pp / -6.2pp | -14.6% | -1.9pp |
| ice hockey | Asian Handicap -0.5 | Away receiving | 1.30-1.59 | 272 | +8.3pp | +3.1 | +13.9pp / +5.8pp | +8.2% | +1.3pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,693 | -1.4pp | -3.0 | -0.9pp / -2.4pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,693 | +1.4pp | +3.0 | +0.9pp / +2.4pp | -5.1% | +1.2pp |
| football | 2nd Half - Away Team Clean Sheet | Yes | 1.60-2.19 | 4,373 | +2.3pp | +3.0 | +2.0pp / +2.9pp | -5.0% | +1.7pp |
| ice hockey | Handicap 1:0 | Away level | 2.20-3.99 | 630 | +5.8pp | +3.0 | +8.2pp / +4.8pp | +6.2% | +1.7pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 6,769 | +0.0pp | +3.0 | +0.0pp / +0.1pp | -35.3% | +0.0pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 134,770 | 3,718 | -0.005 | 0.022 | -0.2 | 0.000 |
| basketball | 98,081 | 1,506 | +0.090 | 0.047 | +1.9 | 0.000 |
| ice hockey | 24,724 | 1,048 | +0.056 | 0.081 | +0.7 | 0.000 |
| american football | 3,568 | 164 | -0.075 | 0.181 | -0.4 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 788 | 426 | -0.100 | 0.148 | -0.7 | 0.000 |
| cricket | 216 | 110 | +0.240 | 0.368 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 35,952 | 5,824 | +0.8pp | +1.4 | -7.2% |
| all sports | form 15pp+ below price | 34,093 | 5,699 | -1.0pp | -1.6 | -8.6% |
| all sports | form 5-15pp above | 58,107 | 6,526 | +0.6pp | +1.5 | -6.7% |
| all sports | form 5-15pp below | 57,605 | 6,555 | -0.4pp | -1.0 | -8.3% |
| all sports | form within 5pp | 78,632 | 6,265 | +0.0pp | +0.3 | -7.4% |
| american football | form 15pp+ above price | 468 | 125 | +0.2pp | +0.1 | -6.4% |
| american football | form 15pp+ below price | 472 | 126 | -0.5pp | -0.1 | -7.4% |
| american football | form 5-15pp above | 751 | 157 | -2.3pp | -0.8 | -11.7% |
| american football | form 5-15pp below | 756 | 157 | +2.5pp | +0.8 | -2.5% |
| american football | form within 5pp | 1,121 | 145 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 13,033 | 1,344 | +2.0pp | +1.7 | -3.8% |
| basketball | form 15pp+ below price | 13,267 | 1,349 | -2.0pp | -1.7 | -11.1% |
| basketball | form 5-15pp above | 21,514 | 1,478 | +1.7pp | +2.0 | -4.1% |
| basketball | form 5-15pp below | 21,521 | 1,478 | -1.7pp | -2.0 | -10.6% |
| basketball | form within 5pp | 28,746 | 1,402 | -0.0pp | -0.5 | -6.9% |
| cricket | form 5-15pp above | 39 | 39 | +5.7pp | +0.8 | +0.3% |
| cricket | form 5-15pp below | 48 | 48 | -7.1pp | -1.0 | -21.0% |
| cricket | form within 5pp | 77 | 44 | -0.7pp | -0.3 | -9.7% |
| football | form 15pp+ above price | 19,775 | 3,478 | +0.0pp | +0.1 | -9.6% |
| football | form 15pp+ below price | 17,714 | 3,297 | -0.3pp | -0.5 | -7.2% |
| football | form 5-15pp above | 29,227 | 3,623 | -0.1pp | -0.1 | -8.5% |
| football | form 5-15pp below | 28,820 | 3,631 | +0.4pp | +1.0 | -7.0% |
| football | form within 5pp | 39,234 | 3,539 | +0.0pp | +0.6 | -7.9% |
| ice hockey | form 15pp+ above price | 1,951 | 687 | +1.4pp | +0.7 | -4.2% |
| ice hockey | form 15pp+ below price | 2,036 | 698 | -1.5pp | -0.8 | -8.3% |
| ice hockey | form 5-15pp above | 6,016 | 997 | +0.3pp | +0.3 | -6.4% |
| ice hockey | form 5-15pp below | 5,927 | 998 | -0.1pp | -0.1 | -6.7% |
| ice hockey | form within 5pp | 8,794 | 950 | +0.0pp | +0.2 | -7.0% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 95 | 95 | -0.8pp | -0.2 | -14.9% |
| volleyball | form 15pp+ below price | 132 | 132 | +3.2pp | +0.9 | -0.9% |
| volleyball | form 5-15pp above | 155 | 155 | +1.8pp | +0.5 | -7.4% |
| volleyball | form 5-15pp below | 167 | 167 | -0.2pp | -0.1 | -7.2% |
| volleyball | form within 5pp | 239 | 125 | -0.0pp | -0.1 | -5.1% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
