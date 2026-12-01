# What the engine has learned (auto, 2026-12-01 10:26 UTC)

Rebuilt every night by `engine/learn.py` from **5,053,106 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-01). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (15 of 1289 slices; chance alone would give about 3.5)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,665 | -0.6pp | -4.7 | -0.6pp / -0.6pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,344 | +1.6pp | +4.5 | +1.7pp / +1.6pp | -9.2% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,419 | +1.8pp | +4.4 | +1.2pp / +2.5pp | -1.3% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,100 | -3.9pp | -4.1 | -3.4pp / -4.5pp | -44.0% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,647 | +2.4pp | +3.8 | +2.5pp / +2.3pp | -4.0% | +1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,095 | -1.5pp | -3.6 | -0.9pp / -2.2pp | -34.3% | -1.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,365 | +2.4pp | +3.6 | +2.9pp / +2.0pp | -4.5% | +1.8pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,038 | -3.8pp | -3.5 | -2.9pp / -4.7pp | -10.2% | -2.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,470 | -0.8pp | -3.4 | -0.5pp / -1.2pp | -40.5% | -0.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,415 | +3.3pp | +3.4 | +2.9pp / +3.8pp | -0.7% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 737 | +6.0pp | +3.3 | +4.6pp / +7.4pp | +3.5% | +2.0pp |
| football | GG/NG | Yes | 2.20-3.99 | 753 | +5.9pp | +3.2 | +4.3pp / +7.4pp | +2.8% | +2.0pp |
| football | GG/NG | No | 1.30-1.59 | 950 | -5.0pp | -3.1 | -2.3pp / -7.5pp | -14.8% | -1.9pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 6,652 | -0.4pp | -3.0 | -0.3pp / -0.6pp | -28.2% | -0.3pp |
| football | GG/NG | No | 2.20-3.99 | 3,128 | +2.6pp | +3.0 | +2.1pp / +3.2pp | -4.2% | +1.8pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 115,480 | 3,214 | +0.005 | 0.024 | +0.2 | 0.000 |
| basketball | 78,678 | 1,188 | +0.067 | 0.052 | +1.3 | 0.000 |
| ice hockey | 19,801 | 827 | +0.040 | 0.093 | +0.4 | 0.000 |
| american football | 3,503 | 161 | -0.052 | 0.186 | -0.3 | 0.000 |
| rugby | 2,029 | 50 | -0.095 | 0.154 | -0.6 | 0.000 |
| volleyball | 638 | 344 | -0.094 | 0.170 | -0.6 | 0.000 |
| cricket | 178 | 90 | +0.190 | 0.409 | +0.5 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 29,615 | 4,896 | +0.8pp | +1.3 | -7.2% |
| all sports | form 15pp+ below price | 27,942 | 4,766 | -0.9pp | -1.4 | -8.5% |
| all sports | form 5-15pp above | 48,604 | 5,479 | +0.3pp | +0.8 | -7.2% |
| all sports | form 5-15pp below | 48,203 | 5,501 | -0.1pp | -0.3 | -7.7% |
| all sports | form within 5pp | 66,097 | 5,269 | -0.0pp | -0.4 | -7.5% |
| american football | form 15pp+ above price | 449 | 122 | +0.7pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 452 | 123 | -1.1pp | -0.2 | -8.5% |
| american football | form 5-15pp above | 743 | 154 | -2.2pp | -0.7 | -11.5% |
| american football | form 5-15pp below | 748 | 154 | +2.4pp | +0.8 | -2.6% |
| american football | form within 5pp | 1,111 | 143 | -0.0pp | -1.0 | -7.7% |
| basketball | form 15pp+ above price | 10,373 | 1,062 | +1.5pp | +1.1 | -4.9% |
| basketball | form 15pp+ below price | 10,592 | 1,066 | -1.4pp | -1.0 | -9.9% |
| basketball | form 5-15pp above | 17,273 | 1,165 | +1.2pp | +1.3 | -5.0% |
| basketball | form 5-15pp below | 17,304 | 1,164 | -1.2pp | -1.3 | -9.7% |
| basketball | form within 5pp | 23,136 | 1,105 | -0.0pp | -0.7 | -7.0% |
| cricket | form 5-15pp above | 33 | 33 | +0.5pp | +0.1 | -12.1% |
| cricket | form 5-15pp below | 42 | 42 | -2.7pp | -0.4 | -13.5% |
| cricket | form within 5pp | 61 | 35 | -0.6pp | -0.2 | -8.8% |
| football | form 15pp+ above price | 16,554 | 3,000 | +0.4pp | +0.7 | -8.9% |
| football | form 15pp+ below price | 14,721 | 2,830 | -0.7pp | -0.9 | -8.0% |
| football | form 5-15pp above | 25,211 | 3,137 | -0.1pp | -0.2 | -8.6% |
| football | form 5-15pp below | 24,875 | 3,141 | +0.5pp | +1.0 | -6.8% |
| football | form within 5pp | 34,119 | 3,070 | +0.0pp | +0.1 | -7.9% |
| ice hockey | form 15pp+ above price | 1,552 | 551 | +1.6pp | +0.8 | -3.6% |
| ice hockey | form 15pp+ below price | 1,620 | 559 | -1.8pp | -0.9 | -8.7% |
| ice hockey | form 5-15pp above | 4,825 | 793 | -0.2pp | -0.2 | -7.2% |
| ice hockey | form 5-15pp below | 4,744 | 794 | +0.4pp | +0.4 | -5.7% |
| ice hockey | form within 5pp | 7,060 | 756 | -0.1pp | -0.8 | -7.4% |
| rugby | form 15pp+ above price | 572 | 50 | -2.8pp | -0.6 | -11.0% |
| rugby | form 15pp+ below price | 412 | 48 | +4.9pp | +0.7 | +5.3% |
| rugby | form 5-15pp above | 357 | 44 | +0.8pp | +0.2 | -5.6% |
| rugby | form 5-15pp below | 319 | 44 | -2.7pp | -0.6 | -14.3% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 74 | 74 | -0.4pp | -0.1 | -12.3% |
| volleyball | form 15pp+ below price | 101 | 101 | +2.9pp | +0.7 | -1.1% |
| volleyball | form 5-15pp above | 127 | 127 | +1.5pp | +0.4 | -8.8% |
| volleyball | form 5-15pp below | 137 | 137 | -0.2pp | -0.0 | -6.8% |
| volleyball | form within 5pp | 199 | 104 | -0.0pp | -0.1 | -5.3% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,178 | 470 | +0.2pp | +0.5 | -6.7% |
| researched, not vetoed: same markets | 103,106 | 5,286 | -0.1pp | -0.6 | -6.3% |
| research picks | 2,276 | 1,876 | -0.0pp | -0.0 | -4.3% |
