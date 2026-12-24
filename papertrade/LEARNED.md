# What the engine has learned (auto, 2026-12-24 02:11 UTC)

Rebuilt every night by `engine/learn.py` from **5,365,137 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-24). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (19 of 1347 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,042 | -0.6pp | -4.6 | -0.7pp / -0.4pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,710 | +1.6pp | +4.5 | +1.9pp / +1.0pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,777 | +1.8pp | +4.4 | +1.4pp / +2.7pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,179 | -3.8pp | -4.0 | -4.8pp / -1.7pp | -42.8% | -1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,147 | -4.0pp | -3.8 | -3.6pp / -4.7pp | -10.5% | -2.3pp |
| football | Winning Margin | other | 2.20-3.99 | 3,877 | +2.3pp | +3.8 | +2.5pp / +2.0pp | -4.3% | +1.7pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,547 | +2.5pp | +3.8 | +2.6pp / +2.1pp | -4.3% | +1.9pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,545 | +3.5pp | +3.7 | +3.3pp / +4.0pp | -0.2% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,431 | -1.5pp | -3.7 | -1.2pp / -2.3pp | -34.2% | -1.2pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.1pp | +4.5% | +1.7pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,833 | -0.8pp | -3.2 | -0.5pp / -1.3pp | -39.7% | -0.6pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,805 | +1.7pp | +3.2 | +1.2pp / +2.8pp | -8.6% | +1.3pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,029 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.3% | -0.3pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 788 | +5.6pp | +3.2 | +5.2pp / +6.4pp | +2.6% | +1.9pp |
| football | GG/NG | Yes | 2.20-3.99 | 811 | +5.5pp | +3.1 | +5.7pp / +5.0pp | +1.9% | +1.9pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,817 | -1.4pp | -3.1 | -0.9pp / -2.3pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,817 | +1.4pp | +3.1 | +0.9pp / +2.3pp | -5.1% | +1.2pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,163 | -3.2pp | -3.0 | -3.4pp / -2.8pp | -12.8% | -1.9pp |
| football | Handicap 0:1 | Home level | 2.20-3.99 | 4,583 | -2.0pp | -3.0 | -1.1pp / -4.0pp | -17.7% | -1.5pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 139,518 | 3,842 | -0.010 | 0.022 | -0.5 | 0.000 |
| basketball | 116,837 | 1,787 | +0.094 | 0.043 | +2.2 | 0.000 |
| ice hockey | 28,198 | 1,183 | +0.104 | 0.077 | +1.4 | 0.000 |
| american football | 3,749 | 170 | -0.028 | 0.174 | -0.2 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 875 | 472 | +0.001 | 0.143 | +0.0 | 0.000 |
| cricket | 227 | 116 | +0.177 | 0.359 | +0.5 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 39,581 | 6,285 | +1.0pp | +1.8 | -6.7% |
| all sports | form 15pp+ below price | 37,671 | 6,159 | -1.2pp | -2.0 | -8.9% |
| all sports | form 5-15pp above | 63,947 | 7,082 | +0.5pp | +1.3 | -6.8% |
| all sports | form 5-15pp below | 63,393 | 7,113 | -0.3pp | -0.8 | -8.0% |
| all sports | form within 5pp | 87,054 | 6,796 | +0.0pp | +0.4 | -7.4% |
| american football | form 15pp+ above price | 516 | 131 | +0.9pp | +0.2 | -5.5% |
| american football | form 15pp+ below price | 521 | 132 | -1.3pp | -0.3 | -8.9% |
| american football | form 5-15pp above | 776 | 163 | -1.2pp | -0.4 | -9.5% |
| american football | form 5-15pp below | 781 | 163 | +1.3pp | +0.4 | -4.6% |
| american football | form within 5pp | 1,155 | 150 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 15,479 | 1,579 | +2.3pp | +2.1 | -3.1% |
| basketball | form 15pp+ below price | 15,767 | 1,585 | -2.3pp | -2.1 | -11.6% |
| basketball | form 5-15pp above | 25,515 | 1,752 | +1.2pp | +1.6 | -5.0% |
| basketball | form 5-15pp below | 25,539 | 1,754 | -1.2pp | -1.5 | -9.6% |
| basketball | form within 5pp | 34,537 | 1,667 | -0.0pp | -0.6 | -6.9% |
| cricket | form 15pp+ below price | 30 | 30 | +7.5pp | +0.9 | +8.3% |
| cricket | form 5-15pp above | 41 | 41 | +2.8pp | +0.4 | -4.6% |
| cricket | form 5-15pp below | 50 | 50 | -6.8pp | -1.0 | -20.8% |
| cricket | form within 5pp | 82 | 47 | -0.1pp | -0.1 | -8.0% |
| football | form 15pp+ above price | 20,604 | 3,595 | -0.0pp | -0.1 | -9.7% |
| football | form 15pp+ below price | 18,426 | 3,407 | -0.3pp | -0.4 | -7.0% |
| football | form 5-15pp above | 30,216 | 3,745 | -0.1pp | -0.2 | -8.5% |
| football | form 5-15pp below | 29,763 | 3,753 | +0.5pp | +1.1 | -6.9% |
| football | form within 5pp | 40,509 | 3,656 | +0.1pp | +0.8 | -7.9% |
| ice hockey | form 15pp+ above price | 2,248 | 781 | +2.5pp | +1.4 | -1.9% |
| ice hockey | form 15pp+ below price | 2,338 | 791 | -2.5pp | -1.5 | -9.9% |
| ice hockey | form 5-15pp above | 6,817 | 1,127 | +0.7pp | +0.8 | -5.4% |
| ice hockey | form 5-15pp below | 6,705 | 1,128 | -0.5pp | -0.6 | -7.6% |
| ice hockey | form within 5pp | 10,090 | 1,080 | +0.0pp | +0.2 | -7.3% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 104 | 104 | +0.9pp | +0.2 | -10.3% |
| volleyball | form 15pp+ below price | 145 | 145 | +1.5pp | +0.4 | -3.5% |
| volleyball | form 5-15pp above | 177 | 177 | +3.1pp | +0.9 | -6.0% |
| volleyball | form 5-15pp below | 189 | 189 | -1.8pp | -0.6 | -10.1% |
| volleyball | form within 5pp | 260 | 136 | -0.2pp | -0.4 | -5.5% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
