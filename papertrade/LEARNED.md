# What the engine has learned (auto, 2026-12-24 17:51 UTC)

Rebuilt every night by `engine/learn.py` from **5,376,887 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-24). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (19 of 1351 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,053 | -0.6pp | -4.7 | -0.7pp / -0.4pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,721 | +1.6pp | +4.5 | +1.9pp / +1.0pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,788 | +1.8pp | +4.3 | +1.4pp / +2.6pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,181 | -3.8pp | -4.0 | -4.8pp / -1.8pp | -42.9% | -1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,148 | -4.0pp | -3.9 | -3.6pp / -4.8pp | -10.6% | -2.4pp |
| football | Winning Margin | other | 2.20-3.99 | 3,885 | +2.4pp | +3.9 | +2.5pp / +2.0pp | -4.2% | +1.7pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,554 | +2.5pp | +3.8 | +2.6pp / +2.1pp | -4.3% | +1.9pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,546 | +3.6pp | +3.8 | +3.3pp / +4.1pp | -0.2% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,441 | -1.5pp | -3.7 | -1.2pp / -2.3pp | -34.2% | -1.2pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.1pp | +4.5% | +1.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,040 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.3% | -0.3pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,844 | -0.8pp | -3.2 | -0.5pp / -1.3pp | -39.6% | -0.6pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,814 | +1.7pp | +3.2 | +1.2pp / +2.7pp | -8.7% | +1.3pp |
| football | GG/NG | Yes | 2.20-3.99 | 813 | +5.5pp | +3.2 | +5.7pp / +5.1pp | +1.9% | +1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 791 | +5.6pp | +3.2 | +5.2pp / +6.3pp | +2.5% | +1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,842 | -1.4pp | -3.1 | -0.9pp / -2.4pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,842 | +1.4pp | +3.1 | +0.9pp / +2.4pp | -5.1% | +1.2pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,171 | -3.3pp | -3.1 | -3.4pp / -3.0pp | -12.9% | -1.9pp |
| football | Handicap 0:1 | Home level | 2.20-3.99 | 4,588 | -2.0pp | -3.0 | -1.1pp / -3.9pp | -17.7% | -1.5pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 140,389 | 3,867 | -0.013 | 0.022 | -0.6 | 0.000 |
| basketball | 119,321 | 1,815 | +0.097 | 0.042 | +2.3 | 0.000 |
| ice hockey | 28,393 | 1,193 | +0.101 | 0.076 | +1.3 | 0.000 |
| american football | 3,805 | 172 | -0.035 | 0.174 | -0.2 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 889 | 479 | -0.012 | 0.142 | -0.1 | 0.000 |
| cricket | 237 | 122 | +0.253 | 0.356 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 40,016 | 6,343 | +1.0pp | +1.9 | -6.6% |
| all sports | form 15pp+ below price | 38,108 | 6,214 | -1.2pp | -2.1 | -8.9% |
| all sports | form 5-15pp above | 64,751 | 7,151 | +0.5pp | +1.3 | -6.8% |
| all sports | form 5-15pp below | 64,184 | 7,183 | -0.3pp | -0.8 | -8.0% |
| all sports | form within 5pp | 88,217 | 6,859 | +0.0pp | +0.4 | -7.4% |
| american football | form 15pp+ above price | 517 | 132 | +0.8pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 522 | 133 | -1.2pp | -0.3 | -8.8% |
| american football | form 5-15pp above | 791 | 165 | -1.4pp | -0.5 | -10.0% |
| american football | form 5-15pp below | 796 | 165 | +1.6pp | +0.5 | -4.1% |
| american football | form within 5pp | 1,179 | 152 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 15,785 | 1,604 | +2.4pp | +2.2 | -2.8% |
| basketball | form 15pp+ below price | 16,082 | 1,610 | -2.4pp | -2.2 | -11.7% |
| basketball | form 5-15pp above | 26,073 | 1,780 | +1.2pp | +1.6 | -4.9% |
| basketball | form 5-15pp below | 26,085 | 1,782 | -1.2pp | -1.6 | -9.5% |
| basketball | form within 5pp | 35,296 | 1,694 | -0.0pp | -0.7 | -6.9% |
| cricket | form 15pp+ below price | 32 | 32 | +5.2pp | +0.7 | +5.3% |
| cricket | form 5-15pp above | 42 | 42 | +4.2pp | +0.6 | -1.3% |
| cricket | form 5-15pp below | 52 | 52 | -7.3pp | -1.1 | -21.5% |
| cricket | form within 5pp | 86 | 49 | -0.1pp | -0.1 | -7.6% |
| football | form 15pp+ above price | 20,702 | 3,618 | -0.1pp | -0.2 | -9.8% |
| football | form 15pp+ below price | 18,517 | 3,426 | -0.2pp | -0.3 | -6.8% |
| football | form 5-15pp above | 30,404 | 3,770 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 29,953 | 3,778 | +0.5pp | +1.2 | -6.8% |
| football | form within 5pp | 40,813 | 3,681 | +0.1pp | +0.8 | -7.9% |
| ice hockey | form 15pp+ above price | 2,274 | 786 | +2.4pp | +1.4 | -2.0% |
| ice hockey | form 15pp+ below price | 2,363 | 796 | -2.4pp | -1.4 | -9.8% |
| ice hockey | form 5-15pp above | 6,855 | 1,136 | +0.7pp | +0.7 | -5.5% |
| ice hockey | form 5-15pp below | 6,739 | 1,137 | -0.5pp | -0.5 | -7.5% |
| ice hockey | form within 5pp | 10,162 | 1,087 | +0.0pp | +0.3 | -7.3% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 107 | 107 | +0.4pp | +0.1 | -11.1% |
| volleyball | form 15pp+ below price | 148 | 148 | +1.8pp | +0.5 | -2.8% |
| volleyball | form 5-15pp above | 181 | 181 | +3.2pp | +0.9 | -6.0% |
| volleyball | form 5-15pp below | 193 | 193 | -1.9pp | -0.6 | -10.3% |
| volleyball | form within 5pp | 260 | 136 | -0.2pp | -0.4 | -5.5% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
