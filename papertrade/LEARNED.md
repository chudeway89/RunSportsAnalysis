# What the engine has learned (auto, 2026-12-25 02:07 UTC)

Rebuilt every night by `engine/learn.py` from **5,381,403 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-25). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (18 of 1351 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,060 | -0.6pp | -4.7 | -0.7pp / -0.4pp | -23.2% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,728 | +1.6pp | +4.5 | +1.9pp / +1.0pp | -9.4% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,794 | +1.8pp | +4.3 | +1.4pp / +2.5pp | -1.4% | +1.4pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,183 | -3.8pp | -4.1 | -4.8pp / -1.8pp | -43.0% | -1.7pp |
| football | Winning Margin | other | 2.20-3.99 | 3,889 | +2.4pp | +3.9 | +2.5pp / +2.1pp | -4.1% | +1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,148 | -4.0pp | -3.9 | -3.6pp / -4.8pp | -10.6% | -2.4pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,557 | +2.5pp | +3.8 | +2.6pp / +2.1pp | -4.3% | +1.9pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,546 | +3.6pp | +3.8 | +3.3pp / +4.1pp | -0.2% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,447 | -1.5pp | -3.7 | -1.2pp / -2.3pp | -34.1% | -1.2pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.1pp | +4.5% | +1.7pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,047 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.3% | -0.3pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,818 | +1.7pp | +3.2 | +1.2pp / +2.8pp | -8.7% | +1.3pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,853 | -1.4pp | -3.2 | -0.9pp / -2.4pp | -9.9% | -1.3pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,853 | +1.4pp | +3.2 | +0.9pp / +2.4pp | -5.0% | +1.3pp |
| football | GG/NG | Yes | 2.20-3.99 | 813 | +5.5pp | +3.2 | +5.7pp / +5.1pp | +1.9% | +1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 791 | +5.6pp | +3.2 | +5.2pp / +6.3pp | +2.5% | +1.9pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,851 | -0.8pp | -3.2 | -0.5pp / -1.2pp | -39.0% | -0.6pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,173 | -3.2pp | -3.0 | -3.4pp / -2.8pp | -12.8% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 140,774 | 3,878 | -0.015 | 0.022 | -0.7 | 0.000 |
| basketball | 119,450 | 1,817 | +0.096 | 0.042 | +2.3 | 0.000 |
| ice hockey | 28,477 | 1,196 | +0.098 | 0.076 | +1.3 | 0.000 |
| american football | 3,835 | 173 | -0.034 | 0.174 | -0.2 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 889 | 479 | -0.012 | 0.142 | -0.1 | 0.000 |
| cricket | 237 | 122 | +0.253 | 0.356 | +0.7 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 40,103 | 6,357 | +0.9pp | +1.7 | -6.7% |
| all sports | form 15pp+ below price | 38,186 | 6,228 | -1.2pp | -2.0 | -8.8% |
| all sports | form 5-15pp above | 64,885 | 7,168 | +0.5pp | +1.2 | -6.8% |
| all sports | form 5-15pp below | 64,315 | 7,199 | -0.3pp | -0.8 | -8.0% |
| all sports | form within 5pp | 88,415 | 6,876 | +0.0pp | +0.4 | -7.4% |
| american football | form 15pp+ above price | 517 | 132 | +0.8pp | +0.2 | -5.6% |
| american football | form 15pp+ below price | 522 | 133 | -1.2pp | -0.3 | -8.8% |
| american football | form 5-15pp above | 794 | 166 | -1.5pp | -0.5 | -10.0% |
| american football | form 5-15pp below | 799 | 166 | +1.6pp | +0.5 | -4.0% |
| american football | form within 5pp | 1,203 | 153 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 15,802 | 1,606 | +2.4pp | +2.2 | -2.9% |
| basketball | form 15pp+ below price | 16,100 | 1,612 | -2.4pp | -2.2 | -11.7% |
| basketball | form 5-15pp above | 26,100 | 1,782 | +1.2pp | +1.5 | -4.9% |
| basketball | form 5-15pp below | 26,112 | 1,784 | -1.2pp | -1.5 | -9.5% |
| basketball | form within 5pp | 35,336 | 1,696 | -0.0pp | -0.7 | -6.9% |
| cricket | form 15pp+ below price | 32 | 32 | +5.2pp | +0.7 | +5.3% |
| cricket | form 5-15pp above | 42 | 42 | +4.2pp | +0.6 | -1.3% |
| cricket | form 5-15pp below | 52 | 52 | -7.3pp | -1.1 | -21.5% |
| cricket | form within 5pp | 86 | 49 | -0.1pp | -0.1 | -7.6% |
| football | form 15pp+ above price | 20,768 | 3,628 | -0.2pp | -0.3 | -10.0% |
| football | form 15pp+ below price | 18,573 | 3,436 | -0.1pp | -0.2 | -6.7% |
| football | form 5-15pp above | 30,491 | 3,781 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 30,039 | 3,788 | +0.5pp | +1.2 | -6.8% |
| football | form within 5pp | 40,903 | 3,692 | +0.1pp | +0.8 | -7.9% |
| ice hockey | form 15pp+ above price | 2,278 | 788 | +2.4pp | +1.4 | -2.0% |
| ice hockey | form 15pp+ below price | 2,367 | 798 | -2.4pp | -1.4 | -9.8% |
| ice hockey | form 5-15pp above | 6,872 | 1,139 | +0.6pp | +0.7 | -5.6% |
| ice hockey | form 5-15pp below | 6,754 | 1,140 | -0.4pp | -0.4 | -7.4% |
| ice hockey | form within 5pp | 10,206 | 1,090 | +0.0pp | +0.3 | -7.3% |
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
