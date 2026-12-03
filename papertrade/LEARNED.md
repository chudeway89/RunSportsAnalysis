# What the engine has learned (auto, 2026-12-03 13:24 UTC)

Rebuilt every night by `engine/learn.py` from **5,224,151 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-03). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (19 of 1311 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,888 | -0.6pp | -4.8 | -0.6pp / -0.6pp | -23.5% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,561 | +1.6pp | +4.6 | +1.7pp / +1.5pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,632 | +1.9pp | +4.5 | +1.4pp / +2.4pp | -1.3% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,148 | -3.8pp | -4.0 | -3.6pp / -4.1pp | -43.0% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,772 | +2.4pp | +3.9 | +2.6pp / +2.3pp | -4.0% | +1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,294 | -1.6pp | -3.8 | -1.0pp / -2.2pp | -34.6% | -1.3pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,461 | +2.5pp | +3.8 | +3.0pp / +2.1pp | -4.2% | +1.9pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,123 | -3.9pp | -3.7 | -2.9pp / -5.0pp | -10.4% | -2.3pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,511 | +3.5pp | +3.6 | +3.0pp / +3.9pp | -0.4% | +2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,683 | -0.8pp | -3.5 | -0.5pp / -1.2pp | -40.5% | -0.7pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 757 | +5.9pp | +3.3 | +4.9pp / +6.9pp | +3.4% | +2.0pp |
| football | GG/NG | Yes | 2.20-3.99 | 777 | +5.8pp | +3.3 | +4.6pp / +7.0pp | +2.7% | +2.0pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,875 | -0.4pp | -3.3 | -0.2pp / -0.6pp | -28.4% | -0.4pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,697 | +1.7pp | +3.2 | +0.4pp / +2.9pp | -8.4% | +1.3pp |
| football | Away Team Total Corners | Under | 4.00+ | 935 | +4.2pp | +3.1 | +1.6pp / +7.1pp | +4.0% | +1.6pp |
| football | GG/NG | No | 1.30-1.59 | 984 | -4.9pp | -3.1 | -2.5pp / -7.1pp | -14.7% | -1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,561 | -1.4pp | -3.1 | -0.5pp / -2.1pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,561 | +1.4pp | +3.1 | +0.5pp / +2.1pp | -5.1% | +1.2pp |
| football | Half Time/Full Time Correct Score | other | 4.00+ | 6,693 | +0.0pp | +3.0 | +0.0pp / +0.1pp | -35.4% | +0.0pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 129,796 | 3,580 | -0.008 | 0.023 | -0.3 | 0.000 |
| basketball | 91,428 | 1,389 | +0.072 | 0.048 | +1.5 | 0.000 |
| ice hockey | 23,281 | 982 | +0.021 | 0.085 | +0.2 | 0.000 |
| american football | 3,503 | 161 | -0.052 | 0.186 | -0.3 | 0.000 |
| rugby | 2,029 | 50 | -0.095 | 0.154 | -0.6 | 0.000 |
| volleyball | 745 | 403 | -0.083 | 0.152 | -0.6 | 0.000 |
| cricket | 197 | 100 | +0.368 | 0.411 | +0.9 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 34,229 | 5,537 | +0.7pp | +1.2 | -7.5% |
| all sports | form 15pp+ below price | 32,431 | 5,408 | -0.8pp | -1.3 | -8.4% |
| all sports | form 5-15pp above | 55,153 | 6,196 | +0.4pp | +1.0 | -7.1% |
| all sports | form 5-15pp below | 54,663 | 6,226 | -0.2pp | -0.4 | -7.8% |
| all sports | form within 5pp | 74,669 | 5,960 | +0.0pp | +0.4 | -7.4% |
| american football | form 15pp+ above price | 449 | 122 | +0.7pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 452 | 123 | -1.1pp | -0.2 | -8.5% |
| american football | form 5-15pp above | 743 | 154 | -2.2pp | -0.7 | -11.5% |
| american football | form 5-15pp below | 748 | 154 | +2.4pp | +0.8 | -2.6% |
| american football | form within 5pp | 1,111 | 143 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 12,214 | 1,244 | +1.6pp | +1.3 | -4.8% |
| basketball | form 15pp+ below price | 12,441 | 1,248 | -1.6pp | -1.3 | -10.5% |
| basketball | form 5-15pp above | 20,074 | 1,363 | +1.4pp | +1.6 | -4.6% |
| basketball | form 5-15pp below | 20,088 | 1,363 | -1.4pp | -1.6 | -10.0% |
| basketball | form within 5pp | 26,611 | 1,294 | -0.0pp | -0.7 | -6.9% |
| cricket | form 5-15pp above | 35 | 35 | +3.1pp | +0.4 | -6.8% |
| cricket | form 5-15pp below | 45 | 45 | -3.8pp | -0.5 | -15.8% |
| cricket | form within 5pp | 73 | 42 | -0.7pp | -0.3 | -9.0% |
| football | form 15pp+ above price | 19,028 | 3,350 | +0.1pp | +0.2 | -9.3% |
| football | form 15pp+ below price | 17,044 | 3,171 | -0.4pp | -0.6 | -7.4% |
| football | form 5-15pp above | 28,114 | 3,488 | -0.1pp | -0.3 | -8.7% |
| football | form 5-15pp below | 27,701 | 3,495 | +0.5pp | +1.3 | -6.8% |
| football | form within 5pp | 37,909 | 3,410 | +0.1pp | +0.9 | -7.8% |
| ice hockey | form 15pp+ above price | 1,834 | 643 | +1.0pp | +0.5 | -5.1% |
| ice hockey | form 15pp+ below price | 1,913 | 654 | -1.1pp | -0.6 | -7.4% |
| ice hockey | form 5-15pp above | 5,647 | 938 | -0.3pp | -0.2 | -7.7% |
| ice hockey | form 5-15pp below | 5,567 | 939 | +0.5pp | +0.5 | -5.7% |
| ice hockey | form within 5pp | 8,320 | 894 | -0.0pp | -0.2 | -7.0% |
| rugby | form 15pp+ above price | 572 | 50 | -2.8pp | -0.6 | -11.0% |
| rugby | form 15pp+ below price | 412 | 48 | +4.9pp | +0.7 | +5.3% |
| rugby | form 5-15pp above | 357 | 44 | +0.8pp | +0.2 | -5.6% |
| rugby | form 5-15pp below | 319 | 44 | -2.7pp | -0.6 | -14.3% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 90 | 90 | -1.1pp | -0.2 | -15.3% |
| volleyball | form 15pp+ below price | 124 | 124 | +3.1pp | +0.8 | -0.9% |
| volleyball | form 5-15pp above | 146 | 146 | +2.5pp | +0.6 | -5.5% |
| volleyball | form 5-15pp below | 159 | 159 | -0.5pp | -0.1 | -7.3% |
| volleyball | form within 5pp | 226 | 118 | -0.3pp | -0.5 | -5.7% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,801 | 507 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 114,468 | 5,868 | -0.0pp | -0.3 | -6.3% |
| research picks | 2,459 | 2,033 | +0.4pp | +0.4 | -3.7% |
