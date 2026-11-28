# What the engine has learned (auto, 2026-11-28 19:03 UTC)

Rebuilt every night by `engine/learn.py` from **4,761,585 settled outcomes** on every market of every fixture (2026-10-12 to 2026-11-28). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (17 of 1254 slices; chance alone would give about 3.4)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 6,291 | -0.6pp | -4.5 | -0.6pp / -0.6pp | -23.1% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 5,994 | +1.6pp | +4.4 | +1.7pp / +1.5pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,061 | +1.8pp | +4.3 | +1.2pp / +2.6pp | -1.3% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,046 | -3.8pp | -3.8 | -3.5pp / -4.1pp | -43.2% | -1.6pp |
| football | Winning Margin | other | 2.20-3.99 | 3,438 | +2.5pp | +3.8 | +2.5pp / +2.4pp | -3.8% | +1.7pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 5,742 | -1.6pp | -3.6 | -0.8pp / -2.5pp | -34.4% | -1.2pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,098 | +2.5pp | +3.6 | +2.8pp / +2.2pp | -4.3% | +1.8pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,255 | +3.5pp | +3.4 | +3.4pp / +3.5pp | -0.1% | +2.1pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 1,906 | -3.8pp | -3.4 | -3.4pp / -4.2pp | -10.1% | -2.1pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,109 | -0.8pp | -3.3 | -0.5pp / -1.2pp | -40.6% | -0.7pp |
| football | GG/NG | No | 2.20-3.99 | 2,972 | +2.9pp | +3.2 | +1.9pp / +3.9pp | -3.5% | +1.9pp |
| football | GG/NG | Yes | 2.20-3.99 | 715 | +5.9pp | +3.2 | +3.9pp / +8.0pp | +2.9% | +1.9pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 701 | +5.8pp | +3.1 | +4.5pp / +7.2pp | +3.1% | +1.8pp |
| football | Teams to Score | Both teams | 1.30-1.59 | 3,350 | -2.6pp | -3.1 | -1.5pp / -3.6pp | -11.6% | -1.8pp |
| football | 1st Half - Handicap | Home level | 4.00+ | 6,511 | -0.9pp | -3.1 | -0.2pp / -1.7pp | -28.3% | -0.8pp |
| football | Handicap 0:5 | Away level | <1.30 | 171 | +4.2pp | +3.1 | +0.6pp / +7.0pp | +1.9% | +0.4pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,226 | +1.7pp | +3.0 | +0.7pp / +2.7pp | -8.5% | +1.3pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 90,023 | 2,498 | +0.010 | 0.027 | +0.4 | 0.000 |
| basketball | 62,629 | 936 | +0.046 | 0.059 | +0.8 | 0.000 |
| ice hockey | 15,526 | 657 | +0.077 | 0.105 | +0.7 | 0.000 |
| american football | 2,356 | 97 | +0.081 | 0.240 | +0.3 | 0.000 |
| volleyball | 487 | 265 | -0.208 | 0.185 | -1.1 | 0.000 |
| cricket | 145 | 73 | -0.043 | 0.438 | -0.1 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 23,063 | 3,821 | +0.7pp | +1.0 | -7.4% |
| all sports | form 15pp+ below price | 21,764 | 3,716 | -0.9pp | -1.2 | -8.4% |
| all sports | form 5-15pp above | 38,071 | 4,255 | +0.3pp | +0.6 | -7.3% |
| all sports | form 5-15pp below | 37,726 | 4,272 | -0.1pp | -0.3 | -7.7% |
| all sports | form within 5pp | 52,176 | 4,108 | -0.0pp | -0.6 | -7.5% |
| american football | form 15pp+ above price | 293 | 76 | +2.7pp | +0.5 | -2.9% |
| american football | form 15pp+ below price | 295 | 77 | -3.2pp | -0.6 | -12.8% |
| american football | form 5-15pp above | 516 | 94 | -1.4pp | -0.4 | -9.8% |
| american football | form 5-15pp below | 519 | 94 | +1.6pp | +0.4 | -4.0% |
| american football | form within 5pp | 733 | 92 | -0.1pp | -1.0 | -7.6% |
| basketball | form 15pp+ above price | 8,191 | 839 | +0.7pp | +0.5 | -6.5% |
| basketball | form 15pp+ below price | 8,367 | 843 | -0.7pp | -0.5 | -8.7% |
| basketball | form 5-15pp above | 13,794 | 915 | +1.0pp | +1.0 | -5.5% |
| basketball | form 5-15pp below | 13,790 | 914 | -1.1pp | -1.0 | -9.3% |
| basketball | form within 5pp | 18,487 | 865 | -0.0pp | -0.4 | -6.9% |
| cricket | form 5-15pp below | 35 | 35 | -6.4pp | -0.8 | -22.8% |
| football | form 15pp+ above price | 12,818 | 2,341 | +0.6pp | +0.9 | -8.4% |
| football | form 15pp+ below price | 11,382 | 2,200 | -1.0pp | -1.2 | -8.4% |
| football | form 5-15pp above | 19,612 | 2,445 | -0.1pp | -0.2 | -8.5% |
| football | form 5-15pp below | 19,338 | 2,447 | +0.4pp | +0.7 | -7.0% |
| football | form within 5pp | 26,873 | 2,398 | -0.0pp | -0.2 | -7.8% |
| ice hockey | form 15pp+ above price | 1,226 | 442 | +2.5pp | +1.0 | -1.7% |
| ice hockey | form 15pp+ below price | 1,280 | 448 | -2.6pp | -1.1 | -10.3% |
| ice hockey | form 5-15pp above | 3,733 | 627 | +0.2pp | +0.1 | -6.5% |
| ice hockey | form 5-15pp below | 3,676 | 629 | +0.3pp | +0.2 | -6.0% |
| ice hockey | form within 5pp | 5,611 | 596 | -0.1pp | -0.8 | -8.1% |
| rugby | form 15pp+ above price | 445 | 37 | -2.0pp | -0.4 | -8.9% |
| rugby | form 15pp+ below price | 323 | 36 | +4.7pp | +0.6 | +5.5% |
| rugby | form 5-15pp above | 265 | 31 | -2.4pp | -0.5 | -11.7% |
| rugby | form 5-15pp below | 238 | 31 | +0.5pp | +0.1 | -8.1% |
| volleyball | form 15pp+ above price | 56 | 56 | -5.4pp | -0.9 | -27.8% |
| volleyball | form 15pp+ below price | 80 | 80 | +6.3pp | +1.4 | +3.8% |
| volleyball | form 5-15pp above | 89 | 89 | +1.3pp | +0.3 | -8.0% |
| volleyball | form 5-15pp below | 98 | 98 | -0.4pp | -0.1 | -6.3% |
| volleyball | form within 5pp | 164 | 85 | +0.0pp | +0.1 | -4.9% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 6,076 | 393 | +0.1pp | +0.3 | -6.8% |
| researched, not vetoed: same markets | 86,463 | 4,352 | -0.1pp | -0.5 | -6.3% |
| research picks | 1,942 | 1,583 | -0.5pp | -0.5 | -5.0% |
