# What the engine has learned (auto, 2026-12-25 17:58 UTC)

Rebuilt every night by `engine/learn.py` from **5,391,834 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-25). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (19 of 1353 slices; chance alone would give about 3.7)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,068 | -0.6pp | -4.6 | -0.7pp / -0.4pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,735 | +1.6pp | +4.5 | +1.9pp / +0.9pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,802 | +1.8pp | +4.3 | +1.4pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,186 | -3.8pp | -4.1 | -4.8pp / -1.9pp | -43.1% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,894 | +2.4pp | +3.9 | +2.5pp / +2.1pp | -4.2% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,148 | -4.0pp | -3.9 | -3.6pp / -4.8pp | -10.6% | -2.4pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,546 | +3.6pp | +3.8 | +3.3pp / +4.1pp | -0.2% | +2.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,572 | +2.4pp | +3.7 | +2.6pp / +2.0pp | -4.5% | +1.8pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,453 | -1.5pp | -3.6 | -1.2pp / -2.2pp | -34.1% | -1.2pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.1pp | +4.5% | +1.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,055 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.3% | -0.3pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 802 | +5.5pp | +3.1 | +5.2pp / +6.1pp | +2.4% | +1.9pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,827 | +1.6pp | +3.1 | +1.2pp / +2.6pp | -8.8% | +1.3pp |
| football | GG/NG | Yes | 2.20-3.99 | 823 | +5.4pp | +3.1 | +5.7pp / +4.7pp | +1.6% | +1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,884 | -1.4pp | -3.1 | -0.9pp / -2.3pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,884 | +1.4pp | +3.1 | +0.9pp / +2.3pp | -5.1% | +1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,859 | -0.7pp | -3.1 | -0.5pp / -1.2pp | -38.8% | -0.6pp |
| basketball | Handicap (incl. overtime) -8.5 | Home giving | 1.60-2.19 | 665 | -5.8pp | -3.0 | -3.8pp / -8.4pp | -17.6% | -1.8pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,177 | -3.2pp | -3.0 | -3.4pp / -2.8pp | -12.8% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 141,634 | 3,909 | -0.016 | 0.022 | -0.7 | 0.000 |
| basketball | 121,085 | 1,837 | +0.094 | 0.042 | +2.2 | 0.000 |
| ice hockey | 28,788 | 1,208 | +0.108 | 0.075 | +1.4 | 0.000 |
| american football | 3,889 | 175 | -0.048 | 0.173 | -0.3 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 899 | 484 | -0.008 | 0.142 | -0.1 | 0.000 |
| cricket | 237 | 122 | +0.253 | 0.356 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 40,466 | 6,414 | +0.9pp | +1.7 | -6.7% |
| all sports | form 15pp+ below price | 38,501 | 6,282 | -1.2pp | -2.0 | -8.8% |
| all sports | form 5-15pp above | 65,516 | 7,234 | +0.4pp | +1.1 | -6.9% |
| all sports | form 5-15pp below | 64,940 | 7,265 | -0.3pp | -0.7 | -7.9% |
| all sports | form within 5pp | 89,351 | 6,941 | +0.0pp | +0.5 | -7.4% |
| american football | form 15pp+ above price | 521 | 133 | +0.4pp | +0.1 | -6.4% |
| american football | form 15pp+ below price | 526 | 134 | -0.8pp | -0.2 | -8.0% |
| american football | form 5-15pp above | 809 | 168 | -1.6pp | -0.5 | -10.3% |
| american football | form 5-15pp below | 814 | 168 | +1.7pp | +0.6 | -3.8% |
| american football | form within 5pp | 1,219 | 155 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 15,960 | 1,622 | +2.4pp | +2.2 | -2.9% |
| basketball | form 15pp+ below price | 16,262 | 1,628 | -2.4pp | -2.2 | -11.6% |
| basketball | form 5-15pp above | 26,463 | 1,802 | +1.0pp | +1.4 | -5.2% |
| basketball | form 5-15pp below | 26,476 | 1,804 | -1.0pp | -1.4 | -9.2% |
| basketball | form within 5pp | 35,924 | 1,716 | -0.0pp | -0.6 | -7.0% |
| cricket | form 15pp+ below price | 32 | 32 | +5.2pp | +0.7 | +5.3% |
| cricket | form 5-15pp above | 42 | 42 | +4.2pp | +0.6 | -1.3% |
| cricket | form 5-15pp below | 52 | 52 | -7.3pp | -1.1 | -21.5% |
| cricket | form within 5pp | 86 | 49 | -0.1pp | -0.1 | -7.6% |
| football | form 15pp+ above price | 20,935 | 3,657 | -0.2pp | -0.4 | -10.1% |
| football | form 15pp+ below price | 18,689 | 3,463 | -0.1pp | -0.1 | -6.6% |
| football | form 5-15pp above | 30,666 | 3,812 | -0.1pp | -0.2 | -8.5% |
| football | form 5-15pp below | 30,211 | 3,819 | +0.5pp | +1.1 | -6.9% |
| football | form within 5pp | 41,133 | 3,721 | +0.1pp | +0.8 | -7.9% |
| ice hockey | form 15pp+ above price | 2,311 | 798 | +2.7pp | +1.6 | -1.4% |
| ice hockey | form 15pp+ below price | 2,399 | 807 | -2.8pp | -1.6 | -10.5% |
| ice hockey | form 5-15pp above | 6,949 | 1,151 | +0.7pp | +0.7 | -5.5% |
| ice hockey | form 5-15pp below | 6,827 | 1,152 | -0.5pp | -0.5 | -7.4% |
| ice hockey | form within 5pp | 10,302 | 1,101 | +0.0pp | +0.4 | -7.3% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 108 | 108 | +0.8pp | +0.2 | -10.2% |
| volleyball | form 15pp+ below price | 149 | 149 | +1.5pp | +0.4 | -3.5% |
| volleyball | form 5-15pp above | 182 | 182 | +2.9pp | +0.8 | -6.6% |
| volleyball | form 5-15pp below | 194 | 194 | -1.6pp | -0.5 | -9.8% |
| volleyball | form within 5pp | 266 | 139 | -0.2pp | -0.4 | -5.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
