# What the engine has learned (auto, 2026-12-23 18:05 UTC)

Rebuilt every night by `engine/learn.py` from **5,347,394 settled outcomes** on every market of every fixture (2026-10-12 to 2026-12-23). Read by `build_tickets.py`. A number is only "learned" when it holds in both halves of the period, clears 3 standard errors (clustered by fixture) and survives shrinkage by sample size.

## 1. Where the house probability misses (19 of 1342 slices; chance alone would give about 3.6)

| Sport | Market | Side | Odds | Fixtures | Actual − house | z | Early / late | Flat ROI | Correction applied |
|---|---|---|---|---|---|---|---|---|---|
| football | 1X2 & Over/Under 3.5 | other | 4.00+ | 7,027 | -0.6pp | -4.6 | -0.7pp / -0.4pp | -23.3% | -0.5pp |
| football | 1X2 & Over/Under 3.5 | other | 2.20-3.99 | 6,697 | +1.6pp | +4.5 | +1.8pp / +1.1pp | -9.3% | +1.3pp |
| football | 1st Half - Over/Under | Under | <1.30 | 6,763 | +1.8pp | +4.4 | +1.4pp / +2.5pp | -1.4% | +1.5pp |
| football | Home Team or Over 2.5 | No | 4.00+ | 1,174 | -3.8pp | -4.1 | -5.0pp / -1.6pp | -43.2% | -1.7pp |
| football | Away Team Total Corners | Over | 1.30-1.59 | 2,145 | -4.0pp | -3.9 | -3.7pp / -4.7pp | -10.6% | -2.4pp |
| football | Handicap 0:1 | Draw level | 2.20-3.99 | 4,537 | +2.5pp | +3.8 | +2.7pp / +1.9pp | -4.3% | +1.9pp |
| football | Winning Margin | other | 2.20-3.99 | 3,862 | +2.3pp | +3.7 | +2.7pp / +1.3pp | -4.4% | +1.7pp |
| football | Away Team Total Corners | Under | 2.20-3.99 | 2,542 | +3.5pp | +3.7 | +3.5pp / +3.7pp | -0.2% | +2.2pp |
| football | 1st Half - Over/Under | Over | 4.00+ | 6,418 | -1.5pp | -3.7 | -1.2pp / -2.3pp | -34.1% | -1.2pp |
| football | 1st Half - Multigoals | other | 4.00+ | 6,817 | -0.8pp | -3.3 | -0.5pp / -1.3pp | -39.9% | -0.6pp |
| football | GG/NG | Yes | 2.20-3.99 | 807 | +5.7pp | +3.3 | +5.4pp / +6.3pp | +2.4% | +2.0pp |
| football | Teams to Score | Both teams | 2.20-3.99 | 785 | +5.7pp | +3.3 | +5.1pp / +7.0pp | +3.0% | +2.0pp |
| football | Away Team Total Corners | Under | 4.00+ | 942 | +4.4pp | +3.2 | +2.6pp / +8.0pp | +4.5% | +1.7pp |
| football | Handicap 0:1 | Draw level | 4.00+ | 5,800 | +1.7pp | +3.2 | +1.2pp / +2.6pp | -8.6% | +1.3pp |
| football | 1X2 & Over/Under 4.5 | other | 4.00+ | 7,014 | -0.4pp | -3.2 | -0.4pp / -0.5pp | -28.3% | -0.3pp |
| football | Odd/Even | Even | 1.60-2.19 | 12,800 | -1.4pp | -3.1 | -0.9pp / -2.4pp | -9.8% | -1.2pp |
| football | Odd/Even | Odd | 1.60-2.19 | 12,800 | +1.4pp | +3.1 | +0.9pp / +2.4pp | -5.1% | +1.2pp |
| football | GG/NG | No | 1.30-1.59 | 1,023 | -4.7pp | -3.0 | -4.1pp / -5.7pp | -14.4% | -1.9pp |
| football | Asian Handicap 0.5 | Home receiving | 1.60-2.19 | 2,162 | -3.2pp | -3.0 | -3.4pp / -2.8pp | -12.8% | -1.9pp |

## 2. Did the automated form research beat the price?

Each night the last-10 trend of both teams is stored for every market *before* kick-off (`papertrade/form/`). `b` is the weight that best explains results in `p = house + b × (trend − house)`: 0 means the price already contains the form, 1 means form is right and the price is wrong.

| Sport | Outcomes | Fixtures | b | SE | z | Weight used |
|---|---|---|---|---|---|---|
| football | 138,738 | 3,825 | -0.010 | 0.022 | -0.5 | 0.000 |
| basketball | 110,927 | 1,706 | +0.101 | 0.044 | +2.3 | 0.000 |
| ice hockey | 27,277 | 1,148 | +0.100 | 0.078 | +1.3 | 0.000 |
| american football | 3,687 | 168 | -0.003 | 0.176 | -0.0 | 0.000 |
| rugby | 2,052 | 51 | -0.113 | 0.154 | -0.7 | 0.000 |
| volleyball | 856 | 462 | +0.002 | 0.144 | +0.0 | 0.000 |
| cricket | 225 | 115 | +0.173 | 0.359 | +0.5 | 0.000 |

| Sport | Form v price | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|---|
| all sports | form 15pp+ above price | 38,678 | 6,170 | +1.0pp | +1.8 | -6.7% |
| all sports | form 15pp+ below price | 36,777 | 6,045 | -1.2pp | -2.1 | -9.0% |
| all sports | form 5-15pp above | 62,310 | 6,947 | +0.6pp | +1.5 | -6.7% |
| all sports | form 5-15pp below | 61,742 | 6,977 | -0.4pp | -1.0 | -8.2% |
| all sports | form within 5pp | 84,445 | 6,664 | +0.0pp | +0.2 | -7.5% |
| american football | form 15pp+ above price | 501 | 129 | +1.6pp | +0.4 | -4.0% |
| american football | form 15pp+ below price | 506 | 130 | -2.0pp | -0.5 | -10.1% |
| american football | form 5-15pp above | 770 | 161 | -1.2pp | -0.4 | -9.6% |
| american football | form 5-15pp below | 775 | 161 | +1.4pp | +0.4 | -4.6% |
| american football | form within 5pp | 1,135 | 148 | -0.0pp | -1.0 | -7.7% |
| baseball | form 5-15pp above | 45 | 32 | -15.3pp | -2.2 | -36.4% |
| baseball | form 5-15pp below | 44 | 31 | +16.7pp | +2.4 | +23.4% |
| basketball | form 15pp+ above price | 14,853 | 1,513 | +2.4pp | +2.1 | -3.0% |
| basketball | form 15pp+ below price | 15,120 | 1,519 | -2.4pp | -2.2 | -11.8% |
| basketball | form 5-15pp above | 24,232 | 1,675 | +1.4pp | +1.8 | -4.7% |
| basketball | form 5-15pp below | 24,235 | 1,676 | -1.4pp | -1.7 | -10.0% |
| basketball | form within 5pp | 32,487 | 1,589 | -0.0pp | -0.9 | -7.0% |
| cricket | form 15pp+ below price | 30 | 30 | +7.5pp | +0.9 | +8.3% |
| cricket | form 5-15pp above | 41 | 41 | +2.8pp | +0.4 | -4.6% |
| cricket | form 5-15pp below | 50 | 50 | -6.8pp | -1.0 | -20.8% |
| cricket | form within 5pp | 80 | 46 | -0.1pp | -0.1 | -9.1% |
| football | form 15pp+ above price | 20,440 | 3,578 | -0.0pp | -0.0 | -9.7% |
| football | form 15pp+ below price | 18,294 | 3,391 | -0.3pp | -0.4 | -7.0% |
| football | form 5-15pp above | 30,061 | 3,728 | -0.1pp | -0.3 | -8.6% |
| football | form 5-15pp below | 29,616 | 3,736 | +0.5pp | +1.2 | -6.8% |
| football | form within 5pp | 40,327 | 3,641 | +0.1pp | +0.7 | -7.9% |
| ice hockey | form 15pp+ above price | 2,151 | 752 | +2.0pp | +1.1 | -2.9% |
| ice hockey | form 15pp+ below price | 2,240 | 763 | -2.1pp | -1.2 | -9.5% |
| ice hockey | form 5-15pp above | 6,630 | 1,094 | +0.9pp | +1.0 | -5.0% |
| ice hockey | form 5-15pp below | 6,517 | 1,095 | -0.7pp | -0.7 | -7.8% |
| ice hockey | form within 5pp | 9,739 | 1,046 | +0.0pp | +0.1 | -7.2% |
| rugby | form 15pp+ above price | 582 | 51 | -3.4pp | -0.7 | -12.1% |
| rugby | form 15pp+ below price | 419 | 49 | +5.6pp | +0.8 | +6.6% |
| rugby | form 5-15pp above | 360 | 45 | +0.3pp | +0.1 | -6.4% |
| rugby | form 5-15pp below | 322 | 45 | -2.4pp | -0.6 | -13.7% |
| rugby | form within 5pp | 369 | 39 | +0.0pp | +0.0 | -6.6% |
| volleyball | form 15pp+ above price | 103 | 103 | +1.2pp | +0.3 | -9.5% |
| volleyball | form 15pp+ below price | 143 | 143 | +1.2pp | +0.3 | -3.9% |
| volleyball | form 5-15pp above | 171 | 171 | +2.8pp | +0.8 | -6.8% |
| volleyball | form 5-15pp below | 183 | 183 | -1.5pp | -0.4 | -9.5% |
| volleyball | form within 5pp | 256 | 134 | -0.2pp | -0.4 | -5.1% |

## 3. Our web research against results

| Slice | Outcomes | Fixtures | Actual − house | z | Flat ROI |
|---|---|---|---|---|---|
| vetoed fixtures: short-priced main markets | 7,962 | 521 | +0.2pp | +0.4 | -6.8% |
| researched, not vetoed: same markets | 115,803 | 5,944 | -0.0pp | -0.2 | -6.2% |
| research picks | 2,484 | 2,054 | +0.6pp | +0.7 | -3.4% |
