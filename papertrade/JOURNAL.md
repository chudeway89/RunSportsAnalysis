# Paper-trade learning journal

Written automatically by `.github/workflows/papertrade.yml` via `engine/journal.py`. A market is stakeable only once it shows **PASS** (n ≥ 300, model log-loss below the house, EV ≥ 1.05 picks with ROI > 0).

## Day 1 — 2026-10-12 22:32 UTC
Run: FAILED | snapshot ? outcomes / ? events | failed steps: none
Graded outcomes to date: 1746

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 688 | 0.6476 | 0.6439 | +0.0037 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 284 | 0.6944 | 0.6934 | +0.0009 | 5 | -0.440 | collecting |
| football | 166 | 170 | 0.6168 | 0.6103 | +0.0066 | 11 | -0.220 | collecting |
| basketball | 227 | 170 | 0.6953 | 0.6966 | -0.0013 | 0 | +0.000 | collecting |
| football | 900300 | 158 | 0.6838 | 0.6577 | +0.0261 | 26 | -0.273 | collecting |
| basketball | 228 | 136 | 0.6720 | 0.6722 | -0.0001 | 0 | +0.000 | collecting |
| football | 139 | 42 | 0.6503 | 0.6908 | -0.0406 | 3 | +1.150 | collecting |
| football | 900301 | 36 | 0.4033 | 0.4216 | -0.0183 | 6 | +0.067 | collecting |
| basketball | 219 | 32 | 0.8024 | 0.8160 | -0.0136 | 0 | +0.000 | collecting |
| baseball | 258 | 10 | 0.6834 | 0.7034 | -0.0200 | 0 | +0.000 | collecting |
| baseball | 256 | 10 | 0.6382 | 0.5919 | +0.0462 | 0 | +0.000 | collecting |
| baseball | 251 | 10 | 0.6575 | 0.6529 | +0.0046 | 0 | +0.000 | collecting |

## Day 2 — 2026-10-12 22:44 UTC
Run: OK | snapshot 3467 outcomes / 60 events | failed steps: ['python3 sr_scores.py cache/board_2026-10-12.json']
Graded outcomes to date: 1746

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 688 | 0.6476 | 0.6439 | +0.0037 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 284 | 0.6944 | 0.6934 | +0.0009 | 5 | -0.440 | collecting |
| football | 166 | 170 | 0.6168 | 0.6103 | +0.0066 | 11 | -0.220 | collecting |
| basketball | 227 | 170 | 0.6953 | 0.6966 | -0.0013 | 0 | +0.000 | collecting |
| football | 900300 | 158 | 0.6838 | 0.6577 | +0.0261 | 26 | -0.273 | collecting |
| basketball | 228 | 136 | 0.6720 | 0.6722 | -0.0001 | 0 | +0.000 | collecting |
| football | 139 | 42 | 0.6503 | 0.6908 | -0.0406 | 3 | +1.150 | collecting |
| football | 900301 | 36 | 0.4033 | 0.4216 | -0.0183 | 6 | +0.067 | collecting |
| basketball | 219 | 32 | 0.8024 | 0.8160 | -0.0136 | 0 | +0.000 | collecting |
| baseball | 258 | 10 | 0.6834 | 0.7034 | -0.0200 | 0 | +0.000 | collecting |
| baseball | 256 | 10 | 0.6382 | 0.5919 | +0.0462 | 0 | +0.000 | collecting |
| baseball | 251 | 10 | 0.6575 | 0.6529 | +0.0046 | 0 | +0.000 | collecting |

## Day 3 — 2026-10-13 18:04 UTC
Run: OK | snapshot 3467 outcomes / 60 events | failed steps: ['python3 sr_scores.py cache/board_2026-10-12.json']
Graded outcomes to date: 2275

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 934 | 0.6370 | 0.6345 | +0.0025 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 404 | 0.6790 | 0.6825 | -0.0034 | 7 | +0.236 | **PASS** |
| basketball | 227 | 222 | 0.6923 | 0.6933 | -0.0010 | 0 | +0.000 | collecting |
| football | 166 | 186 | 0.6292 | 0.6132 | +0.0159 | 14 | -0.387 | collecting |
| basketball | 228 | 178 | 0.6763 | 0.6767 | -0.0004 | 0 | +0.000 | collecting |
| football | 900300 | 168 | 0.6710 | 0.6481 | +0.0228 | 26 | -0.273 | collecting |
| football | 139 | 48 | 0.6204 | 0.6922 | -0.0718 | 6 | +1.038 | collecting |
| basketball | 219 | 44 | 0.7091 | 0.7171 | -0.0079 | 0 | +0.000 | collecting |
| football | 900301 | 40 | 0.4025 | 0.4115 | -0.0090 | 7 | -0.086 | collecting |
| baseball | 258 | 20 | 0.6724 | 0.6927 | -0.0204 | 1 | +1.330 | collecting |
| baseball | 256 | 19 | 0.6153 | 0.5804 | +0.0348 | 0 | +0.000 | collecting |
| baseball | 251 | 12 | 0.7021 | 0.6998 | +0.0022 | 0 | +0.000 | collecting |

## Day 4 — 2026-10-14 00:39 UTC
Run: OK | snapshot 5446 outcomes / 101 events | failed steps: none
Graded outcomes to date: 4712

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 1920 | 0.6395 | 0.6374 | +0.0021 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 998 | 0.6355 | 0.6380 | -0.0025 | 15 | +0.324 | **PASS** |
| basketball | 227 | 448 | 0.6890 | 0.6892 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 364 | 0.6843 | 0.6841 | +0.0002 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 332 | 0.6551 | 0.6145 | +0.0406 | 62 | -0.072 | FAIL (house better) |
| football | 166 | 290 | 0.6431 | 0.6269 | +0.0163 | 27 | -0.346 | collecting |
| football | 139 | 122 | 0.6202 | 0.6551 | -0.0349 | 17 | +0.399 | collecting |
| football | 900301 | 106 | 0.6736 | 0.5608 | +0.1128 | 26 | -0.078 | collecting |
| basketball | 219 | 81 | 0.7089 | 0.7168 | -0.0079 | 0 | +0.000 | collecting |
| baseball | 258 | 20 | 0.6724 | 0.6927 | -0.0204 | 1 | +1.330 | collecting |
| baseball | 256 | 19 | 0.6153 | 0.5804 | +0.0348 | 0 | +0.000 | collecting |
| baseball | 251 | 12 | 0.7021 | 0.6998 | +0.0022 | 0 | +0.000 | collecting |

## Day 5 — 2026-10-14 15:46 UTC
Run: OK | snapshot 5446 outcomes / 101 events | failed steps: none
Graded outcomes to date: 5653

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 2348 | 0.6542 | 0.6524 | +0.0018 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 1178 | 0.6451 | 0.6479 | -0.0027 | 15 | +0.324 | **PASS** |
| basketball | 227 | 580 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 490 | 0.6882 | 0.6883 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 354 | 0.6637 | 0.6224 | +0.0412 | 69 | -0.057 | FAIL (house better) |
| football | 166 | 298 | 0.6484 | 0.6321 | +0.0163 | 27 | -0.346 | collecting |
| football | 139 | 122 | 0.6202 | 0.6551 | -0.0349 | 17 | +0.399 | collecting |
| football | 900301 | 112 | 0.6663 | 0.5677 | +0.0986 | 27 | -0.053 | collecting |
| basketball | 219 | 102 | 0.7279 | 0.7434 | -0.0154 | 0 | +0.000 | collecting |
| baseball | 258 | 26 | 0.6803 | 0.6999 | -0.0196 | 1 | +1.330 | collecting |
| baseball | 256 | 25 | 0.5977 | 0.5648 | +0.0329 | 0 | +0.000 | collecting |
| baseball | 251 | 18 | 0.6860 | 0.6838 | +0.0022 | 0 | +0.000 | collecting |

## Day 6 — 2026-10-15 00:09 UTC
Run: OK | snapshot 3094 outcomes / 72 events | failed steps: none
Graded outcomes to date: 8776

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 3738 | 0.6461 | 0.6450 | +0.0011 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 1988 | 0.6390 | 0.6395 | -0.0005 | 39 | +0.149 | **PASS** |
| basketball | 227 | 892 | 0.6857 | 0.6857 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| basketball | 228 | 738 | 0.6880 | 0.6880 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 468 | 0.6574 | 0.5982 | +0.0591 | 91 | -0.184 | FAIL (house better) |
| football | 166 | 394 | 0.6688 | 0.6516 | +0.0172 | 32 | -0.448 | FAIL (house better) |
| football | 139 | 197 | 0.6258 | 0.6306 | -0.0049 | 26 | +0.088 | collecting |
| basketball | 219 | 150 | 0.6979 | 0.7080 | -0.0101 | 0 | +0.000 | collecting |
| football | 900301 | 142 | 0.8186 | 0.6633 | +0.1554 | 34 | -0.171 | collecting |
| baseball | 258 | 26 | 0.6803 | 0.6999 | -0.0196 | 1 | +1.330 | collecting |
| baseball | 256 | 25 | 0.5977 | 0.5648 | +0.0329 | 0 | +0.000 | collecting |
| baseball | 251 | 18 | 0.6860 | 0.6838 | +0.0022 | 0 | +0.000 | collecting |

## Day 7 — 2026-10-15 15:33 UTC
Run: OK | snapshot 3094 outcomes / 72 events | failed steps: none
Graded outcomes to date: 9523

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 3856 | 0.6488 | 0.6475 | +0.0012 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 2038 | 0.6407 | 0.6406 | +0.0001 | 39 | +0.149 | FAIL (house better) |
| basketball | 227 | 938 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 770 | 0.6898 | 0.6900 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 652 | 0.6384 | 0.6011 | +0.0373 | 112 | -0.124 | FAIL (house better) |
| football | 166 | 568 | 0.6574 | 0.6510 | +0.0063 | 32 | -0.448 | FAIL (house better) |
| football | 139 | 245 | 0.6263 | 0.6196 | +0.0067 | 38 | -0.105 | collecting |
| football | 900301 | 194 | 0.7430 | 0.6315 | +0.1116 | 40 | -0.116 | collecting |
| basketball | 219 | 160 | 0.7154 | 0.7256 | -0.0102 | 0 | +0.000 | collecting |
| baseball | 258 | 40 | 0.6428 | 0.6563 | -0.0135 | 2 | +0.165 | collecting |
| baseball | 256 | 38 | 0.6141 | 0.5875 | +0.0266 | 0 | +0.000 | collecting |
| baseball | 251 | 24 | 0.7219 | 0.7223 | -0.0004 | 0 | +0.000 | collecting |

## Day 8 — 2026-10-15 23:56 UTC
Run: OK | snapshot 9088 outcomes / 199 events | failed steps: none
Graded outcomes to date: 11292

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 4308 | 0.6529 | 0.6518 | +0.0011 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 2262 | 0.6344 | 0.6344 | -0.0000 | 39 | +0.149 | **PASS** |
| basketball | 227 | 1078 | 0.6864 | 0.6865 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 900 | 0.6453 | 0.5870 | +0.0582 | 162 | -0.196 | FAIL (house better) |
| basketball | 228 | 890 | 0.6902 | 0.6904 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 848 | 0.6602 | 0.6498 | +0.0103 | 50 | -0.450 | FAIL (house better) |
| football | 139 | 425 | 0.5931 | 0.5901 | +0.0030 | 78 | -0.032 | FAIL (house better) |
| football | 900301 | 285 | 0.7937 | 0.6594 | +0.1343 | 67 | -0.256 | collecting |
| basketball | 219 | 174 | 0.7238 | 0.7327 | -0.0089 | 0 | +0.000 | collecting |
| baseball | 258 | 50 | 0.6361 | 0.6455 | -0.0094 | 3 | -0.223 | collecting |
| baseball | 256 | 46 | 0.5715 | 0.5434 | +0.0282 | 0 | +0.000 | collecting |
| baseball | 251 | 26 | 0.7129 | 0.7130 | -0.0001 | 0 | +0.000 | collecting |

## Day 9 — 2026-10-16 15:19 UTC
Run: OK | snapshot 9088 outcomes / 199 events | failed steps: none
Graded outcomes to date: 12347

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 4832 | 0.6446 | 0.6436 | +0.0011 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 2474 | 0.6418 | 0.6416 | +0.0002 | 42 | +0.198 | FAIL (house better) |
| basketball | 227 | 1192 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 956 | 0.6914 | 0.6917 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 954 | 0.6419 | 0.5900 | +0.0519 | 176 | -0.171 | FAIL (house better) |
| football | 166 | 878 | 0.6567 | 0.6473 | +0.0095 | 51 | -0.425 | FAIL (house better) |
| football | 139 | 431 | 0.5908 | 0.5888 | +0.0020 | 81 | -0.028 | FAIL (house better) |
| football | 900301 | 299 | 0.7849 | 0.6565 | +0.1284 | 70 | -0.268 | collecting |
| basketball | 219 | 197 | 0.7221 | 0.7299 | -0.0078 | 0 | +0.000 | collecting |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 10 — 2026-10-17 00:03 UTC
Run: OK | snapshot 2224 outcomes / 103 events | failed steps: none
Graded outcomes to date: 15940

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 6514 | 0.6519 | 0.6509 | +0.0010 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 3223 | 0.6413 | 0.6414 | -0.0000 | 43 | +0.206 | **PASS** |
| basketball | 227 | 1690 | 0.6885 | 0.6884 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| basketball | 228 | 1340 | 0.6911 | 0.6914 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 1046 | 0.6301 | 0.5895 | +0.0406 | 184 | -0.124 | FAIL (house better) |
| football | 166 | 942 | 0.6550 | 0.6477 | +0.0074 | 53 | -0.406 | FAIL (house better) |
| football | 139 | 431 | 0.5908 | 0.5888 | +0.0020 | 81 | -0.028 | FAIL (house better) |
| football | 900301 | 337 | 0.7757 | 0.6550 | +0.1208 | 73 | -0.279 | FAIL (house better) |
| basketball | 219 | 283 | 0.7043 | 0.7098 | -0.0055 | 0 | +0.000 | collecting |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 11 — 2026-10-17 14:08 UTC
Run: OK | snapshot 2224 outcomes / 103 events | failed steps: none
Graded outcomes to date: 16502

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 6524 | 0.6520 | 0.6510 | +0.0010 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 3229 | 0.6414 | 0.6414 | -0.0000 | 43 | +0.206 | **PASS** |
| basketball | 227 | 1700 | 0.6885 | 0.6885 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| basketball | 228 | 1350 | 0.6914 | 0.6918 | -0.0004 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 1263 | 0.6459 | 0.6093 | +0.0365 | 224 | -0.152 | FAIL (house better) |
| football | 166 | 1152 | 0.6551 | 0.6506 | +0.0046 | 53 | -0.406 | FAIL (house better) |
| football | 139 | 463 | 0.5897 | 0.5881 | +0.0016 | 87 | -0.013 | FAIL (house better) |
| football | 900301 | 402 | 0.7751 | 0.6637 | +0.1114 | 84 | -0.297 | FAIL (house better) |
| basketball | 219 | 285 | 0.7063 | 0.7123 | -0.0060 | 0 | +0.000 | collecting |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 12 — 2026-10-17 23:30 UTC
Run: OK | snapshot 6344 outcomes / 135 events | failed steps: none
Graded outcomes to date: 17040

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 6524 | 0.6520 | 0.6510 | +0.0010 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 3229 | 0.6414 | 0.6414 | -0.0000 | 43 | +0.206 | **PASS** |
| basketball | 227 | 1700 | 0.6885 | 0.6885 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 1545 | 0.6226 | 0.6035 | +0.0191 | 272 | -0.043 | FAIL (house better) |
| basketball | 228 | 1350 | 0.6914 | 0.6918 | -0.0004 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 1308 | 0.6563 | 0.6554 | +0.0009 | 60 | -0.297 | FAIL (house better) |
| football | 900301 | 494 | 0.7644 | 0.6761 | +0.0882 | 89 | -0.259 | FAIL (house better) |
| football | 139 | 471 | 0.5885 | 0.5892 | -0.0007 | 89 | +0.020 | **PASS** |
| basketball | 219 | 285 | 0.7063 | 0.7123 | -0.0060 | 0 | +0.000 | collecting |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 13 — 2026-10-18 14:25 UTC
Run: OK | snapshot 6344 outcomes / 135 events | failed steps: none
Graded outcomes to date: 19051

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 7040 | 0.6547 | 0.6538 | +0.0010 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 3537 | 0.6427 | 0.6426 | +0.0001 | 45 | +0.219 | FAIL (house better) |
| football | 900300 | 1978 | 0.6244 | 0.6137 | +0.0107 | 325 | +0.026 | FAIL (house better) |
| basketball | 227 | 1792 | 0.6892 | 0.6893 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 1611 | 0.6582 | 0.6554 | +0.0028 | 66 | -0.332 | FAIL (house better) |
| basketball | 228 | 1420 | 0.6904 | 0.6907 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900301 | 621 | 0.7222 | 0.6549 | +0.0673 | 106 | -0.202 | FAIL (house better) |
| football | 139 | 618 | 0.5818 | 0.5864 | -0.0046 | 119 | +0.090 | **PASS** |
| basketball | 219 | 300 | 0.7022 | 0.7089 | -0.0067 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 14 — 2026-10-18 23:49 UTC
Run: OK | snapshot 3068 outcomes / 57 events | failed steps: none
Graded outcomes to date: 22724

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 8556 | 0.6491 | 0.6486 | +0.0005 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 4377 | 0.6458 | 0.6463 | -0.0005 | 49 | +0.156 | **PASS** |
| football | 900300 | 2312 | 0.6229 | 0.6117 | +0.0113 | 366 | -0.013 | FAIL (house better) |
| basketball | 227 | 2112 | 0.6878 | 0.6877 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 166 | 1863 | 0.6593 | 0.6552 | +0.0042 | 71 | -0.379 | FAIL (house better) |
| basketball | 228 | 1656 | 0.6899 | 0.6902 | -0.0004 | 0 | +0.000 | FAIL (picks lose) |
| football | 900301 | 738 | 0.7162 | 0.6549 | +0.0613 | 120 | -0.222 | FAIL (house better) |
| football | 139 | 622 | 0.5830 | 0.5880 | -0.0050 | 120 | +0.097 | **PASS** |
| basketball | 219 | 354 | 0.7002 | 0.7069 | -0.0066 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 15 — 2026-10-19 17:24 UTC
Run: OK | snapshot 3068 outcomes / 57 events | failed steps: none
Graded outcomes to date: 24258

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 9278 | 0.6447 | 0.6442 | +0.0005 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 4675 | 0.6464 | 0.6467 | -0.0002 | 52 | +0.146 | **PASS** |
| football | 900300 | 2426 | 0.6254 | 0.6152 | +0.0102 | 383 | -0.014 | FAIL (house better) |
| basketball | 227 | 2262 | 0.6885 | 0.6885 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 166 | 1925 | 0.6608 | 0.6560 | +0.0048 | 71 | -0.379 | FAIL (house better) |
| basketball | 228 | 1770 | 0.6903 | 0.6908 | -0.0005 | 0 | +0.000 | FAIL (picks lose) |
| football | 900301 | 766 | 0.7251 | 0.6626 | +0.0625 | 122 | -0.235 | FAIL (house better) |
| football | 139 | 642 | 0.5851 | 0.5852 | -0.0001 | 127 | +0.075 | **PASS** |
| basketball | 219 | 380 | 0.6898 | 0.6950 | -0.0052 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 16 — 2026-10-20 00:43 UTC
Run: OK | snapshot 4601 outcomes / 92 events | failed steps: none
Graded outcomes to date: 25221

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 9712 | 0.6472 | 0.6471 | +0.0002 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 4860 | 0.6450 | 0.6448 | +0.0002 | 52 | +0.146 | FAIL (house better) |
| football | 900300 | 2494 | 0.6237 | 0.6160 | +0.0077 | 398 | +0.010 | FAIL (house better) |
| basketball | 227 | 2372 | 0.6883 | 0.6883 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 1993 | 0.6599 | 0.6562 | +0.0037 | 72 | -0.387 | FAIL (house better) |
| basketball | 228 | 1828 | 0.6893 | 0.6897 | -0.0004 | 0 | +0.000 | FAIL (picks lose) |
| football | 900301 | 786 | 0.7224 | 0.6577 | +0.0647 | 127 | -0.221 | FAIL (house better) |
| football | 139 | 642 | 0.5851 | 0.5852 | -0.0001 | 127 | +0.075 | **PASS** |
| basketball | 219 | 400 | 0.6886 | 0.6921 | -0.0035 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 54 | 0.6418 | 0.6462 | -0.0044 | 3 | -0.223 | collecting |
| baseball | 256 | 50 | 0.5787 | 0.5489 | +0.0298 | 0 | +0.000 | collecting |
| baseball | 251 | 30 | 0.7099 | 0.7107 | -0.0009 | 0 | +0.000 | collecting |

## Day 17 — 2026-10-20 15:37 UTC
Run: OK | snapshot 4601 outcomes / 92 events | failed steps: none
Graded outcomes to date: 26525

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 10342 | 0.6460 | 0.6458 | +0.0002 | 0 | +0.000 | FAIL (house better) |
| basketball | 223 | 5133 | 0.6473 | 0.6469 | +0.0004 | 53 | +0.124 | FAIL (house better) |
| football | 900300 | 2554 | 0.6248 | 0.6175 | +0.0073 | 402 | +0.019 | FAIL (house better) |
| basketball | 227 | 2526 | 0.6881 | 0.6882 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2013 | 0.6593 | 0.6552 | +0.0041 | 72 | -0.387 | FAIL (house better) |
| basketball | 228 | 1934 | 0.6900 | 0.6905 | -0.0004 | 0 | +0.000 | FAIL (picks lose) |
| football | 900301 | 808 | 0.7209 | 0.6584 | +0.0625 | 129 | -0.205 | FAIL (house better) |
| football | 139 | 644 | 0.5849 | 0.5857 | -0.0007 | 128 | +0.082 | **PASS** |
| basketball | 219 | 425 | 0.6797 | 0.6826 | -0.0029 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 58 | 0.6465 | 0.6475 | -0.0009 | 3 | -0.223 | collecting |
| baseball | 256 | 54 | 0.5932 | 0.5666 | +0.0266 | 0 | +0.000 | collecting |
| baseball | 251 | 34 | 0.7159 | 0.7173 | -0.0014 | 0 | +0.000 | collecting |

## Day 18 — 2026-10-21 00:11 UTC
Run: OK | snapshot 7278 outcomes / 127 events | failed steps: none
Graded outcomes to date: 29016

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 11416 | 0.6505 | 0.6500 | +0.0005 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 5663 | 0.6475 | 0.6470 | +0.0005 | 68 | -0.005 | FAIL (house better) |
| basketball | 227 | 2816 | 0.6883 | 0.6884 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 2650 | 0.6221 | 0.6166 | +0.0055 | 428 | +0.022 | FAIL (house better) |
| basketball | 228 | 2144 | 0.6898 | 0.6901 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2143 | 0.6577 | 0.6537 | +0.0039 | 72 | -0.387 | FAIL (house better) |
| football | 900301 | 846 | 0.7308 | 0.6626 | +0.0682 | 139 | -0.209 | FAIL (house better) |
| football | 139 | 719 | 0.5804 | 0.5889 | -0.0085 | 144 | +0.109 | **PASS** |
| basketball | 219 | 473 | 0.6697 | 0.6714 | -0.0017 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 58 | 0.6465 | 0.6475 | -0.0009 | 3 | -0.223 | collecting |
| baseball | 256 | 54 | 0.5932 | 0.5666 | +0.0266 | 0 | +0.000 | collecting |
| baseball | 251 | 34 | 0.7159 | 0.7173 | -0.0014 | 0 | +0.000 | collecting |

## Day 19 — 2026-10-21 15:55 UTC
Run: OK | snapshot 7278 outcomes / 127 events | failed steps: none
Graded outcomes to date: 30940

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 12206 | 0.6484 | 0.6480 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 6032 | 0.6491 | 0.6485 | +0.0006 | 69 | -0.020 | FAIL (house better) |
| basketball | 227 | 2996 | 0.6886 | 0.6888 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 2829 | 0.6202 | 0.6148 | +0.0054 | 453 | +0.026 | FAIL (house better) |
| football | 166 | 2311 | 0.6552 | 0.6520 | +0.0031 | 72 | -0.387 | FAIL (house better) |
| basketball | 228 | 2286 | 0.6886 | 0.6888 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900301 | 902 | 0.7319 | 0.6699 | +0.0620 | 144 | -0.185 | FAIL (house better) |
| football | 139 | 719 | 0.5804 | 0.5889 | -0.0085 | 144 | +0.109 | **PASS** |
| basketball | 219 | 507 | 0.6614 | 0.6614 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| baseball | 258 | 60 | 0.6474 | 0.6464 | +0.0011 | 3 | -0.223 | collecting |
| baseball | 256 | 56 | 0.5872 | 0.5613 | +0.0259 | 0 | +0.000 | collecting |
| baseball | 251 | 36 | 0.7123 | 0.7134 | -0.0011 | 0 | +0.000 | collecting |

## Day 20 — 2026-10-22 00:16 UTC
Run: OK | snapshot 5475 outcomes / 105 events | failed steps: none
Graded outcomes to date: 34221

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 13566 | 0.6468 | 0.6466 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 6767 | 0.6476 | 0.6470 | +0.0005 | 85 | +0.089 | FAIL (house better) |
| basketball | 227 | 3460 | 0.6887 | 0.6889 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 2917 | 0.6185 | 0.6135 | +0.0050 | 471 | +0.028 | FAIL (house better) |
| basketball | 228 | 2650 | 0.6889 | 0.6890 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2401 | 0.6547 | 0.6517 | +0.0030 | 75 | -0.412 | FAIL (house better) |
| football | 900301 | 938 | 0.7269 | 0.6683 | +0.0586 | 155 | -0.141 | FAIL (house better) |
| football | 139 | 792 | 0.5815 | 0.5920 | -0.0105 | 155 | +0.103 | **PASS** |
| basketball | 219 | 578 | 0.6684 | 0.6708 | -0.0024 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 60 | 0.6474 | 0.6464 | +0.0011 | 3 | -0.223 | collecting |
| baseball | 256 | 56 | 0.5872 | 0.5613 | +0.0259 | 0 | +0.000 | collecting |
| baseball | 251 | 36 | 0.7123 | 0.7134 | -0.0011 | 0 | +0.000 | collecting |

## Day 21 — 2026-10-22 15:51 UTC
Run: OK | snapshot 5475 outcomes / 105 events | failed steps: none
Graded outcomes to date: 36926

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 14794 | 0.6415 | 0.6414 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 7543 | 0.6516 | 0.6519 | -0.0004 | 87 | +0.096 | **PASS** |
| basketball | 227 | 3680 | 0.6884 | 0.6886 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3029 | 0.6215 | 0.6151 | +0.0065 | 486 | +0.020 | FAIL (house better) |
| basketball | 228 | 2822 | 0.6890 | 0.6892 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2481 | 0.6524 | 0.6503 | +0.0022 | 79 | -0.333 | FAIL (house better) |
| football | 900301 | 972 | 0.7220 | 0.6663 | +0.0557 | 157 | -0.127 | FAIL (house better) |
| football | 139 | 826 | 0.5871 | 0.5983 | -0.0112 | 170 | +0.109 | **PASS** |
| basketball | 219 | 627 | 0.6655 | 0.6676 | -0.0021 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 60 | 0.6474 | 0.6464 | +0.0011 | 3 | -0.223 | collecting |
| baseball | 256 | 56 | 0.5872 | 0.5613 | +0.0259 | 0 | +0.000 | collecting |
| baseball | 251 | 36 | 0.7123 | 0.7134 | -0.0011 | 0 | +0.000 | collecting |

## Day 22 — 2026-10-23 00:14 UTC
Run: OK | snapshot 8164 outcomes / 181 events | failed steps: none
Graded outcomes to date: 39671

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 15626 | 0.6393 | 0.6391 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 8002 | 0.6528 | 0.6536 | -0.0008 | 94 | +0.121 | **PASS** |
| basketball | 227 | 3910 | 0.6886 | 0.6888 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3370 | 0.6244 | 0.6129 | +0.0115 | 555 | -0.020 | FAIL (house better) |
| basketball | 228 | 2986 | 0.6891 | 0.6893 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2861 | 0.6485 | 0.6487 | -0.0002 | 119 | -0.178 | FAIL (picks lose) |
| football | 900301 | 1085 | 0.7076 | 0.6532 | +0.0544 | 190 | -0.116 | FAIL (house better) |
| football | 139 | 1014 | 0.5874 | 0.5896 | -0.0021 | 188 | +0.041 | **PASS** |
| basketball | 219 | 665 | 0.6705 | 0.6748 | -0.0043 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 60 | 0.6474 | 0.6464 | +0.0011 | 3 | -0.223 | collecting |
| baseball | 256 | 56 | 0.5872 | 0.5613 | +0.0259 | 0 | +0.000 | collecting |
| baseball | 251 | 36 | 0.7123 | 0.7134 | -0.0011 | 0 | +0.000 | collecting |

## Day 23 — 2026-10-23 15:42 UTC
Run: OK | snapshot 8164 outcomes / 181 events | failed steps: none
Graded outcomes to date: 41652

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 16656 | 0.6387 | 0.6383 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 8469 | 0.6511 | 0.6518 | -0.0008 | 95 | +0.109 | **PASS** |
| basketball | 227 | 4124 | 0.6883 | 0.6884 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3404 | 0.6230 | 0.6119 | +0.0111 | 567 | -0.021 | FAIL (house better) |
| basketball | 228 | 3144 | 0.6894 | 0.6896 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2879 | 0.6488 | 0.6487 | +0.0001 | 119 | -0.178 | FAIL (house better) |
| football | 900301 | 1099 | 0.7069 | 0.6534 | +0.0535 | 195 | -0.118 | FAIL (house better) |
| football | 139 | 1022 | 0.5869 | 0.5893 | -0.0024 | 192 | +0.036 | **PASS** |
| basketball | 219 | 703 | 0.6663 | 0.6704 | -0.0042 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 60 | 0.6474 | 0.6464 | +0.0011 | 3 | -0.223 | collecting |
| baseball | 256 | 56 | 0.5872 | 0.5613 | +0.0259 | 0 | +0.000 | collecting |
| baseball | 251 | 36 | 0.7123 | 0.7134 | -0.0011 | 0 | +0.000 | collecting |

## Day 24 — 2026-10-24 00:07 UTC
Run: OK | snapshot 8164 outcomes / 181 events | failed steps: none
Graded outcomes to date: 45000

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 18144 | 0.6423 | 0.6418 | +0.0005 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 9137 | 0.6500 | 0.6507 | -0.0007 | 97 | +0.114 | **PASS** |
| basketball | 227 | 4606 | 0.6889 | 0.6891 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3544 | 0.6187 | 0.6138 | +0.0049 | 600 | +0.019 | FAIL (house better) |
| basketball | 228 | 3476 | 0.6890 | 0.6892 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 2985 | 0.6466 | 0.6465 | +0.0000 | 119 | -0.178 | FAIL (house better) |
| football | 900301 | 1147 | 0.7074 | 0.6608 | +0.0466 | 200 | -0.095 | FAIL (house better) |
| football | 139 | 1022 | 0.5869 | 0.5893 | -0.0024 | 192 | +0.036 | **PASS** |
| basketball | 219 | 787 | 0.6584 | 0.6616 | -0.0032 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 60 | 0.6474 | 0.6464 | +0.0011 | 3 | -0.223 | collecting |
| baseball | 256 | 56 | 0.5872 | 0.5613 | +0.0259 | 0 | +0.000 | collecting |
| baseball | 251 | 36 | 0.7123 | 0.7134 | -0.0011 | 0 | +0.000 | collecting |

## Day 25 — 2026-10-24 14:25 UTC
Run: OK | snapshot 8164 outcomes / 181 events | failed steps: none
Graded outcomes to date: 46769

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 18802 | 0.6439 | 0.6436 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 9635 | 0.6504 | 0.6512 | -0.0008 | 98 | +0.103 | **PASS** |
| basketball | 227 | 4716 | 0.6888 | 0.6891 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3776 | 0.6182 | 0.6141 | +0.0041 | 644 | +0.032 | FAIL (house better) |
| basketball | 228 | 3570 | 0.6893 | 0.6895 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3051 | 0.6484 | 0.6482 | +0.0002 | 126 | -0.148 | FAIL (house better) |
| football | 900301 | 1201 | 0.7001 | 0.6574 | +0.0427 | 207 | -0.072 | FAIL (house better) |
| football | 139 | 1026 | 0.5867 | 0.5899 | -0.0032 | 194 | +0.045 | **PASS** |
| basketball | 219 | 819 | 0.6556 | 0.6584 | -0.0029 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 70 | 0.6420 | 0.6323 | +0.0097 | 4 | -0.417 | collecting |
| baseball | 256 | 65 | 0.5609 | 0.5324 | +0.0285 | 0 | +0.000 | collecting |
| baseball | 251 | 38 | 0.6990 | 0.6997 | -0.0006 | 0 | +0.000 | collecting |

## Day 26 — 2026-10-24 23:48 UTC
Run: OK | snapshot 1803 outcomes / 82 events | failed steps: none
Graded outcomes to date: 46769

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 18802 | 0.6439 | 0.6436 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 9635 | 0.6504 | 0.6512 | -0.0008 | 98 | +0.103 | **PASS** |
| basketball | 227 | 4716 | 0.6888 | 0.6891 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3776 | 0.6182 | 0.6141 | +0.0041 | 644 | +0.032 | FAIL (house better) |
| basketball | 228 | 3570 | 0.6893 | 0.6895 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3051 | 0.6484 | 0.6482 | +0.0002 | 126 | -0.148 | FAIL (house better) |
| football | 900301 | 1201 | 0.7001 | 0.6574 | +0.0427 | 207 | -0.072 | FAIL (house better) |
| football | 139 | 1026 | 0.5867 | 0.5899 | -0.0032 | 194 | +0.045 | **PASS** |
| basketball | 219 | 819 | 0.6556 | 0.6584 | -0.0029 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 70 | 0.6420 | 0.6323 | +0.0097 | 4 | -0.417 | collecting |
| baseball | 256 | 65 | 0.5609 | 0.5324 | +0.0285 | 0 | +0.000 | collecting |
| baseball | 251 | 38 | 0.6990 | 0.6997 | -0.0006 | 0 | +0.000 | collecting |

## Day 27 — 2026-10-25 14:57 UTC
Run: OK | snapshot 1803 outcomes / 82 events | failed steps: none
Graded outcomes to date: 47303

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 18802 | 0.6439 | 0.6436 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 9635 | 0.6504 | 0.6512 | -0.0008 | 98 | +0.103 | **PASS** |
| basketball | 227 | 4716 | 0.6888 | 0.6891 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 3988 | 0.6171 | 0.6135 | +0.0036 | 680 | +0.037 | FAIL (house better) |
| basketball | 228 | 3570 | 0.6893 | 0.6895 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3235 | 0.6466 | 0.6456 | +0.0010 | 129 | -0.156 | FAIL (house better) |
| football | 900301 | 1261 | 0.6977 | 0.6569 | +0.0408 | 214 | -0.055 | FAIL (house better) |
| football | 139 | 1104 | 0.5933 | 0.5934 | -0.0001 | 203 | +0.024 | **PASS** |
| basketball | 219 | 819 | 0.6556 | 0.6584 | -0.0029 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 70 | 0.6420 | 0.6323 | +0.0097 | 4 | -0.417 | collecting |
| baseball | 256 | 65 | 0.5609 | 0.5324 | +0.0285 | 0 | +0.000 | collecting |
| baseball | 251 | 38 | 0.6990 | 0.6997 | -0.0006 | 0 | +0.000 | collecting |

## Day 28 — 2026-10-25 23:36 UTC
Run: OK | snapshot 4082 outcomes / 68 events | failed steps: none
Graded outcomes to date: 47911

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 18802 | 0.6439 | 0.6436 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 9635 | 0.6504 | 0.6512 | -0.0008 | 98 | +0.103 | **PASS** |
| basketball | 227 | 4716 | 0.6888 | 0.6891 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4310 | 0.6142 | 0.6141 | +0.0001 | 744 | +0.056 | FAIL (house better) |
| basketball | 228 | 3570 | 0.6893 | 0.6895 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3421 | 0.6477 | 0.6466 | +0.0011 | 138 | -0.127 | FAIL (house better) |
| football | 900301 | 1361 | 0.6927 | 0.6555 | +0.0372 | 223 | -0.039 | FAIL (house better) |
| football | 139 | 1104 | 0.5933 | 0.5934 | -0.0001 | 203 | +0.024 | **PASS** |
| basketball | 219 | 819 | 0.6556 | 0.6584 | -0.0029 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 70 | 0.6420 | 0.6323 | +0.0097 | 4 | -0.417 | collecting |
| baseball | 256 | 65 | 0.5609 | 0.5324 | +0.0285 | 0 | +0.000 | collecting |
| baseball | 251 | 38 | 0.6990 | 0.6997 | -0.0006 | 0 | +0.000 | collecting |

## Day 29 — 2026-10-26 17:14 UTC
Run: OK | snapshot 4082 outcomes / 68 events | failed steps: none
Graded outcomes to date: 49488

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 19504 | 0.6444 | 0.6439 | +0.0005 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 9926 | 0.6503 | 0.6512 | -0.0009 | 99 | +0.120 | **PASS** |
| basketball | 227 | 4846 | 0.6890 | 0.6892 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4462 | 0.6158 | 0.6154 | +0.0004 | 763 | +0.056 | FAIL (house better) |
| basketball | 228 | 3674 | 0.6880 | 0.6880 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3497 | 0.6487 | 0.6469 | +0.0017 | 139 | -0.133 | FAIL (house better) |
| football | 900301 | 1429 | 0.6933 | 0.6565 | +0.0369 | 234 | -0.061 | FAIL (house better) |
| football | 139 | 1134 | 0.5922 | 0.5978 | -0.0057 | 217 | +0.044 | **PASS** |
| basketball | 219 | 837 | 0.6568 | 0.6601 | -0.0033 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 72 | 0.6425 | 0.6337 | +0.0089 | 4 | -0.417 | collecting |
| baseball | 256 | 67 | 0.5712 | 0.5393 | +0.0319 | 0 | +0.000 | collecting |
| baseball | 251 | 40 | 0.6924 | 0.6924 | +0.0000 | 0 | +0.000 | collecting |

## Day 30 — 2026-10-27 00:52 UTC
Run: OK | snapshot 4886 outcomes / 68 events | failed steps: none
Graded outcomes to date: 50796

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 20156 | 0.6451 | 0.6446 | +0.0005 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 10192 | 0.6500 | 0.6507 | -0.0008 | 105 | +0.186 | **PASS** |
| basketball | 227 | 5006 | 0.6894 | 0.6897 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4502 | 0.6163 | 0.6164 | -0.0001 | 767 | +0.058 | **PASS** |
| basketball | 228 | 3802 | 0.6876 | 0.6876 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3513 | 0.6493 | 0.6473 | +0.0020 | 139 | -0.133 | FAIL (house better) |
| football | 900301 | 1445 | 0.6924 | 0.6557 | +0.0368 | 235 | -0.065 | FAIL (house better) |
| football | 139 | 1134 | 0.5922 | 0.5978 | -0.0057 | 217 | +0.044 | **PASS** |
| basketball | 219 | 867 | 0.6531 | 0.6558 | -0.0027 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 72 | 0.6425 | 0.6337 | +0.0089 | 4 | -0.417 | collecting |
| baseball | 256 | 67 | 0.5712 | 0.5393 | +0.0319 | 0 | +0.000 | collecting |
| baseball | 251 | 40 | 0.6924 | 0.6924 | +0.0000 | 0 | +0.000 | collecting |

## Day 31 — 2026-10-27 16:20 UTC
Run: OK | snapshot 4886 outcomes / 68 events | failed steps: none
Graded outcomes to date: 52597

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 21006 | 0.6450 | 0.6446 | +0.0004 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 10650 | 0.6501 | 0.6507 | -0.0006 | 105 | +0.186 | **PASS** |
| basketball | 227 | 5176 | 0.6894 | 0.6897 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4560 | 0.6166 | 0.6171 | -0.0005 | 774 | +0.064 | **PASS** |
| basketball | 228 | 3938 | 0.6881 | 0.6881 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3559 | 0.6502 | 0.6485 | +0.0018 | 139 | -0.133 | FAIL (house better) |
| football | 900301 | 1467 | 0.6930 | 0.6559 | +0.0371 | 238 | -0.077 | FAIL (house better) |
| football | 139 | 1138 | 0.5912 | 0.5981 | -0.0069 | 219 | +0.051 | **PASS** |
| basketball | 219 | 898 | 0.6540 | 0.6568 | -0.0028 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 84 | 0.6476 | 0.6529 | -0.0052 | 6 | +0.157 | collecting |
| baseball | 256 | 77 | 0.5958 | 0.5688 | +0.0269 | 0 | +0.000 | collecting |
| baseball | 251 | 44 | 0.7067 | 0.7081 | -0.0014 | 0 | +0.000 | collecting |

## Day 32 — 2026-10-28 00:49 UTC
Run: OK | snapshot 7273 outcomes / 115 events | failed steps: none
Graded outcomes to date: 55544

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 22460 | 0.6452 | 0.6449 | +0.0003 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 11478 | 0.6486 | 0.6488 | -0.0002 | 137 | +0.100 | **PASS** |
| basketball | 227 | 5502 | 0.6890 | 0.6893 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4586 | 0.6167 | 0.6177 | -0.0010 | 781 | +0.064 | **PASS** |
| basketball | 228 | 4182 | 0.6881 | 0.6881 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3571 | 0.6504 | 0.6485 | +0.0019 | 139 | -0.133 | FAIL (house better) |
| football | 900301 | 1471 | 0.6947 | 0.6578 | +0.0369 | 239 | -0.070 | FAIL (house better) |
| football | 139 | 1138 | 0.5912 | 0.5981 | -0.0069 | 219 | +0.051 | **PASS** |
| basketball | 219 | 951 | 0.6590 | 0.6633 | -0.0043 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 84 | 0.6476 | 0.6529 | -0.0052 | 6 | +0.157 | collecting |
| baseball | 256 | 77 | 0.5958 | 0.5688 | +0.0269 | 0 | +0.000 | collecting |
| baseball | 251 | 44 | 0.7067 | 0.7081 | -0.0014 | 0 | +0.000 | collecting |

## Day 33 — 2026-10-28 17:05 UTC
Run: OK | snapshot 7273 outcomes / 115 events | failed steps: none
Graded outcomes to date: 56841

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 23132 | 0.6460 | 0.6457 | +0.0003 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 11773 | 0.6484 | 0.6487 | -0.0004 | 140 | +0.077 | **PASS** |
| basketball | 227 | 5652 | 0.6891 | 0.6894 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4610 | 0.6172 | 0.6190 | -0.0017 | 791 | +0.068 | **PASS** |
| basketball | 228 | 4286 | 0.6882 | 0.6883 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3593 | 0.6506 | 0.6486 | +0.0021 | 139 | -0.133 | FAIL (house better) |
| football | 900301 | 1473 | 0.6947 | 0.6575 | +0.0372 | 240 | -0.074 | FAIL (house better) |
| football | 139 | 1138 | 0.5912 | 0.5981 | -0.0069 | 219 | +0.051 | **PASS** |
| basketball | 219 | 973 | 0.6575 | 0.6621 | -0.0045 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 86 | 0.6478 | 0.6539 | -0.0061 | 6 | +0.157 | collecting |
| baseball | 256 | 79 | 0.5997 | 0.5746 | +0.0251 | 0 | +0.000 | collecting |
| baseball | 251 | 46 | 0.6949 | 0.6953 | -0.0004 | 0 | +0.000 | collecting |

## Day 34 — 2026-10-29 01:17 UTC
Run: OK | snapshot 3763 outcomes / 76 events | failed steps: none
Graded outcomes to date: 60008

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 24604 | 0.6454 | 0.6452 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 12640 | 0.6486 | 0.6488 | -0.0002 | 173 | +0.100 | **PASS** |
| basketball | 227 | 5958 | 0.6889 | 0.6892 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4713 | 0.6171 | 0.6189 | -0.0018 | 804 | +0.067 | **PASS** |
| basketball | 228 | 4484 | 0.6881 | 0.6882 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3691 | 0.6499 | 0.6475 | +0.0024 | 144 | -0.117 | FAIL (house better) |
| football | 900301 | 1503 | 0.6951 | 0.6577 | +0.0375 | 245 | -0.074 | FAIL (house better) |
| football | 139 | 1176 | 0.5914 | 0.5949 | -0.0034 | 233 | +0.041 | **PASS** |
| basketball | 219 | 1028 | 0.6598 | 0.6653 | -0.0055 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 86 | 0.6478 | 0.6539 | -0.0061 | 6 | +0.157 | collecting |
| baseball | 256 | 79 | 0.5997 | 0.5746 | +0.0251 | 0 | +0.000 | collecting |
| baseball | 251 | 46 | 0.6949 | 0.6953 | -0.0004 | 0 | +0.000 | collecting |

## Day 35 — 2026-10-29 17:23 UTC
Run: OK | snapshot 3763 outcomes / 76 events | failed steps: none
Graded outcomes to date: 62602

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 25580 | 0.6454 | 0.6452 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 13271 | 0.6483 | 0.6485 | -0.0002 | 173 | +0.100 | **PASS** |
| basketball | 227 | 6170 | 0.6887 | 0.6890 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 4945 | 0.6212 | 0.6203 | +0.0009 | 834 | +0.046 | FAIL (house better) |
| basketball | 228 | 4668 | 0.6882 | 0.6883 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3893 | 0.6485 | 0.6459 | +0.0026 | 149 | -0.108 | FAIL (house better) |
| football | 900301 | 1575 | 0.6882 | 0.6524 | +0.0359 | 251 | -0.072 | FAIL (house better) |
| football | 139 | 1211 | 0.5963 | 0.5973 | -0.0010 | 241 | +0.037 | **PASS** |
| basketball | 219 | 1072 | 0.6528 | 0.6577 | -0.0050 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 88 | 0.6492 | 0.6529 | -0.0037 | 6 | +0.157 | collecting |
| baseball | 256 | 81 | 0.5965 | 0.5716 | +0.0248 | 0 | +0.000 | collecting |
| baseball | 251 | 48 | 0.6971 | 0.6978 | -0.0007 | 0 | +0.000 | collecting |

## Day 36 — 2026-10-30 01:26 UTC
Run: OK | snapshot 9082 outcomes / 170 events | failed steps: none
Graded outcomes to date: 63894

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 26144 | 0.6448 | 0.6446 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 13563 | 0.6493 | 0.6494 | -0.0001 | 177 | +0.123 | **PASS** |
| basketball | 227 | 6310 | 0.6886 | 0.6889 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 5001 | 0.6205 | 0.6197 | +0.0007 | 837 | +0.050 | FAIL (house better) |
| basketball | 228 | 4786 | 0.6882 | 0.6884 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 3971 | 0.6482 | 0.6461 | +0.0021 | 149 | -0.108 | FAIL (house better) |
| football | 900301 | 1591 | 0.6859 | 0.6501 | +0.0358 | 251 | -0.072 | FAIL (house better) |
| football | 139 | 1219 | 0.6012 | 0.5986 | +0.0026 | 244 | +0.024 | FAIL (house better) |
| basketball | 219 | 1092 | 0.6514 | 0.6566 | -0.0053 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 88 | 0.6492 | 0.6529 | -0.0037 | 6 | +0.157 | collecting |
| baseball | 256 | 81 | 0.5965 | 0.5716 | +0.0248 | 0 | +0.000 | collecting |
| baseball | 251 | 48 | 0.6971 | 0.6978 | -0.0007 | 0 | +0.000 | collecting |

## Day 37 — 2026-10-30 17:01 UTC
Run: OK | snapshot 9082 outcomes / 170 events | failed steps: none
Graded outcomes to date: 66061

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 27230 | 0.6451 | 0.6448 | +0.0003 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 14059 | 0.6488 | 0.6488 | +0.0000 | 179 | +0.111 | FAIL (house better) |
| basketball | 227 | 6524 | 0.6885 | 0.6888 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 5075 | 0.6194 | 0.6199 | -0.0005 | 847 | +0.060 | **PASS** |
| basketball | 228 | 4950 | 0.6878 | 0.6879 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 166 | 4025 | 0.6473 | 0.6454 | +0.0020 | 149 | -0.108 | FAIL (house better) |
| football | 900301 | 1618 | 0.6839 | 0.6486 | +0.0353 | 252 | -0.070 | FAIL (house better) |
| football | 139 | 1231 | 0.6027 | 0.5990 | +0.0037 | 247 | +0.020 | FAIL (house better) |
| basketball | 219 | 1126 | 0.6516 | 0.6568 | -0.0052 | 0 | +0.000 | FAIL (picks lose) |
| baseball | 258 | 90 | 0.6502 | 0.6537 | -0.0034 | 6 | +0.157 | collecting |
| baseball | 256 | 83 | 0.6049 | 0.5816 | +0.0234 | 0 | +0.000 | collecting |
| baseball | 251 | 50 | 0.6935 | 0.6938 | -0.0003 | 0 | +0.000 | collecting |

## Day 38 — 2026-10-31 01:09 UTC
Run: OK | snapshot 12985 outcomes / 237 events | failed steps: none
Graded outcomes to date: 69702

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 28864 | 0.6443 | 0.6441 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 14851 | 0.6487 | 0.6487 | -0.0000 | 187 | +0.094 | **PASS** |
| basketball | 227 | 7030 | 0.6885 | 0.6887 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 5336 | 0.6878 | 0.6880 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 5193 | 0.6211 | 0.6215 | -0.0004 | 864 | +0.059 | **PASS** |
| football | 166 | 4095 | 0.6484 | 0.6467 | +0.0017 | 150 | -0.101 | FAIL (house better) |
| football | 900301 | 1670 | 0.6774 | 0.6459 | +0.0315 | 259 | -0.057 | FAIL (house better) |
| football | 139 | 1231 | 0.6027 | 0.5990 | +0.0037 | 247 | +0.020 | FAIL (house better) |
| basketball | 219 | 1209 | 0.6514 | 0.6563 | -0.0049 | 1 | -1.000 | FAIL (picks lose) |
| baseball | 258 | 90 | 0.6502 | 0.6537 | -0.0034 | 6 | +0.157 | collecting |
| baseball | 256 | 83 | 0.6049 | 0.5816 | +0.0234 | 0 | +0.000 | collecting |
| baseball | 251 | 50 | 0.6935 | 0.6938 | -0.0003 | 0 | +0.000 | collecting |

## Day 39 — 2026-10-31 16:02 UTC
Run: OK | snapshot 12985 outcomes / 237 events | failed steps: none
Graded outcomes to date: 73778

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 30756 | 0.6441 | 0.6439 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 15913 | 0.6476 | 0.6473 | +0.0004 | 190 | +0.099 | FAIL (house better) |
| basketball | 227 | 7366 | 0.6881 | 0.6884 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 5588 | 0.6877 | 0.6879 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 5421 | 0.6256 | 0.6251 | +0.0005 | 894 | +0.053 | FAIL (house better) |
| football | 166 | 4243 | 0.6482 | 0.6466 | +0.0016 | 153 | -0.118 | FAIL (house better) |
| football | 900301 | 1737 | 0.6734 | 0.6427 | +0.0307 | 265 | -0.054 | FAIL (house better) |
| basketball | 219 | 1274 | 0.6530 | 0.6576 | -0.0047 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1257 | 0.6033 | 0.6008 | +0.0025 | 250 | +0.033 | FAIL (house better) |
| baseball | 258 | 90 | 0.6502 | 0.6537 | -0.0034 | 6 | +0.157 | collecting |
| baseball | 256 | 83 | 0.6049 | 0.5816 | +0.0234 | 0 | +0.000 | collecting |
| baseball | 251 | 50 | 0.6935 | 0.6938 | -0.0003 | 0 | +0.000 | collecting |

## Day 40 — 2026-11-01 00:32 UTC
Run: OK | snapshot 12275 outcomes / 233 events | failed steps: none
Graded outcomes to date: 80577

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 33880 | 0.6449 | 0.6448 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 17426 | 0.6500 | 0.6500 | -0.0000 | 212 | +0.130 | **PASS** |
| basketball | 227 | 8158 | 0.6886 | 0.6889 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 6202 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 5740 | 0.6268 | 0.6278 | -0.0011 | 934 | +0.053 | **PASS** |
| football | 166 | 4459 | 0.6498 | 0.6491 | +0.0007 | 160 | -0.105 | FAIL (house better) |
| football | 900301 | 1830 | 0.6675 | 0.6404 | +0.0271 | 277 | -0.045 | FAIL (house better) |
| basketball | 219 | 1400 | 0.6564 | 0.6603 | -0.0039 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1259 | 0.6033 | 0.6011 | +0.0022 | 251 | +0.037 | FAIL (house better) |
| baseball | 258 | 90 | 0.6502 | 0.6537 | -0.0034 | 6 | +0.157 | collecting |
| baseball | 256 | 83 | 0.6049 | 0.5816 | +0.0234 | 0 | +0.000 | collecting |
| baseball | 251 | 50 | 0.6935 | 0.6938 | -0.0003 | 0 | +0.000 | collecting |

## Day 41 — 2026-11-01 17:07 UTC
Run: OK | snapshot 12275 outcomes / 233 events | failed steps: none
Graded outcomes to date: 85835

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 36276 | 0.6441 | 0.6440 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 18629 | 0.6520 | 0.6515 | +0.0005 | 215 | +0.128 | FAIL (house better) |
| basketball | 227 | 8686 | 0.6887 | 0.6890 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 6604 | 0.6872 | 0.6873 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6064 | 0.6236 | 0.6273 | -0.0037 | 991 | +0.063 | **PASS** |
| football | 166 | 4657 | 0.6488 | 0.6483 | +0.0005 | 165 | -0.121 | FAIL (house better) |
| football | 900301 | 1917 | 0.6661 | 0.6403 | +0.0257 | 294 | -0.025 | FAIL (house better) |
| basketball | 219 | 1478 | 0.6632 | 0.6672 | -0.0040 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1295 | 0.6061 | 0.6025 | +0.0036 | 263 | +0.025 | FAIL (house better) |
| baseball | 258 | 92 | 0.6512 | 0.6555 | -0.0043 | 6 | +0.157 | collecting |
| baseball | 256 | 85 | 0.6014 | 0.5794 | +0.0220 | 0 | +0.000 | collecting |
| baseball | 251 | 52 | 0.6947 | 0.6951 | -0.0004 | 0 | +0.000 | collecting |

## Day 42 — 2026-11-02 01:07 UTC
Run: OK | snapshot 9803 outcomes / 191 events | failed steps: none
Graded outcomes to date: 90972

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 38592 | 0.6461 | 0.6458 | +0.0003 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 19664 | 0.6524 | 0.6521 | +0.0002 | 225 | +0.129 | FAIL (house better) |
| basketball | 227 | 9348 | 0.6885 | 0.6888 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 7030 | 0.6874 | 0.6875 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6330 | 0.6247 | 0.6274 | -0.0027 | 1034 | +0.056 | **PASS** |
| football | 166 | 4855 | 0.6491 | 0.6487 | +0.0004 | 172 | -0.135 | FAIL (house better) |
| football | 900301 | 2004 | 0.6635 | 0.6403 | +0.0232 | 306 | -0.009 | FAIL (house better) |
| basketball | 219 | 1599 | 0.6622 | 0.6655 | -0.0034 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1321 | 0.6076 | 0.6051 | +0.0025 | 265 | +0.025 | FAIL (house better) |
| baseball | 258 | 92 | 0.6512 | 0.6555 | -0.0043 | 6 | +0.157 | collecting |
| baseball | 256 | 85 | 0.6014 | 0.5794 | +0.0220 | 0 | +0.000 | collecting |
| baseball | 251 | 52 | 0.6947 | 0.6951 | -0.0004 | 0 | +0.000 | collecting |

## Day 43 — 2026-11-02 20:44 UTC
Run: OK | snapshot 9803 outcomes / 191 events | failed steps: none
Graded outcomes to date: 93185

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 39628 | 0.6460 | 0.6457 | +0.0003 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 20134 | 0.6513 | 0.6511 | +0.0001 | 225 | +0.129 | FAIL (house better) |
| basketball | 227 | 9588 | 0.6886 | 0.6890 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 7212 | 0.6873 | 0.6874 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6446 | 0.6252 | 0.6278 | -0.0026 | 1040 | +0.054 | **PASS** |
| football | 166 | 4919 | 0.6497 | 0.6490 | +0.0007 | 172 | -0.135 | FAIL (house better) |
| football | 900301 | 2042 | 0.6616 | 0.6374 | +0.0241 | 310 | -0.018 | FAIL (house better) |
| basketball | 219 | 1637 | 0.6613 | 0.6649 | -0.0036 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1350 | 0.6058 | 0.6033 | +0.0026 | 271 | +0.027 | FAIL (house better) |
| baseball | 258 | 92 | 0.6512 | 0.6555 | -0.0043 | 6 | +0.157 | collecting |
| baseball | 256 | 85 | 0.6014 | 0.5794 | +0.0220 | 0 | +0.000 | collecting |
| baseball | 251 | 52 | 0.6947 | 0.6951 | -0.0004 | 0 | +0.000 | collecting |

## Day 44 — 2026-11-03 03:09 UTC
Run: OK | snapshot 5431 outcomes / 83 events | failed steps: none
Graded outcomes to date: 96617

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 41452 | 0.6471 | 0.6469 | +0.0003 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 20847 | 0.6513 | 0.6512 | +0.0001 | 225 | +0.129 | FAIL (house better) |
| basketball | 227 | 9902 | 0.6885 | 0.6888 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 7474 | 0.6877 | 0.6878 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6588 | 0.6264 | 0.6274 | -0.0010 | 1065 | +0.055 | **PASS** |
| football | 166 | 4999 | 0.6501 | 0.6489 | +0.0012 | 181 | -0.159 | FAIL (house better) |
| football | 900301 | 2082 | 0.6566 | 0.6327 | +0.0240 | 316 | -0.012 | FAIL (house better) |
| basketball | 219 | 1692 | 0.6633 | 0.6671 | -0.0038 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1352 | 0.6056 | 0.6033 | +0.0023 | 272 | +0.029 | FAIL (house better) |
| baseball | 258 | 92 | 0.6512 | 0.6555 | -0.0043 | 6 | +0.157 | collecting |
| baseball | 256 | 85 | 0.6014 | 0.5794 | +0.0220 | 0 | +0.000 | collecting |
| baseball | 251 | 52 | 0.6947 | 0.6951 | -0.0004 | 0 | +0.000 | collecting |

## Day 45 — 2026-11-03 18:22 UTC
Run: OK | snapshot 5431 outcomes / 83 events | failed steps: none
Graded outcomes to date: 101201

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 43698 | 0.6487 | 0.6485 | +0.0002 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 21925 | 0.6505 | 0.6503 | +0.0002 | 226 | +0.124 | FAIL (house better) |
| basketball | 227 | 10516 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 8006 | 0.6874 | 0.6876 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6612 | 0.6264 | 0.6275 | -0.0010 | 1065 | +0.055 | **PASS** |
| football | 166 | 5003 | 0.6500 | 0.6489 | +0.0011 | 181 | -0.159 | FAIL (house better) |
| football | 900301 | 2090 | 0.6552 | 0.6314 | +0.0238 | 316 | -0.012 | FAIL (house better) |
| basketball | 219 | 1764 | 0.6608 | 0.6642 | -0.0034 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1352 | 0.6056 | 0.6033 | +0.0023 | 272 | +0.029 | FAIL (house better) |
| baseball | 258 | 94 | 0.6528 | 0.6581 | -0.0052 | 6 | +0.157 | collecting |
| baseball | 256 | 87 | 0.6025 | 0.5822 | +0.0203 | 0 | +0.000 | collecting |
| baseball | 251 | 54 | 0.6846 | 0.6843 | +0.0004 | 0 | +0.000 | collecting |

## Day 46 — 2026-11-04 01:44 UTC
Run: OK | snapshot 6499 outcomes / 110 events | failed steps: none
Graded outcomes to date: 103966

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 44944 | 0.6472 | 0.6471 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 22568 | 0.6499 | 0.6497 | +0.0003 | 248 | +0.126 | FAIL (house better) |
| basketball | 227 | 10782 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 8236 | 0.6871 | 0.6872 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6735 | 0.6257 | 0.6274 | -0.0017 | 1090 | +0.058 | **PASS** |
| football | 166 | 5115 | 0.6489 | 0.6479 | +0.0010 | 184 | -0.164 | FAIL (house better) |
| football | 900301 | 2122 | 0.6538 | 0.6298 | +0.0240 | 322 | -0.020 | FAIL (house better) |
| basketball | 219 | 1805 | 0.6606 | 0.6642 | -0.0036 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1424 | 0.6078 | 0.6035 | +0.0043 | 287 | +0.032 | FAIL (house better) |
| baseball | 258 | 94 | 0.6528 | 0.6581 | -0.0052 | 6 | +0.157 | collecting |
| baseball | 256 | 87 | 0.6025 | 0.5822 | +0.0203 | 0 | +0.000 | collecting |
| baseball | 251 | 54 | 0.6846 | 0.6843 | +0.0004 | 0 | +0.000 | collecting |

## Day 47 — 2026-11-04 18:34 UTC
Run: OK | snapshot 6499 outcomes / 110 events | failed steps: none
Graded outcomes to date: 105370

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 45630 | 0.6472 | 0.6471 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 22828 | 0.6502 | 0.6498 | +0.0003 | 248 | +0.126 | FAIL (house better) |
| basketball | 227 | 10964 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 8398 | 0.6872 | 0.6874 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6771 | 0.6260 | 0.6279 | -0.0019 | 1095 | +0.062 | **PASS** |
| football | 166 | 5139 | 0.6496 | 0.6483 | +0.0013 | 188 | -0.172 | FAIL (house better) |
| football | 900301 | 2140 | 0.6544 | 0.6312 | +0.0232 | 324 | -0.012 | FAIL (house better) |
| basketball | 219 | 1825 | 0.6616 | 0.6652 | -0.0036 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1434 | 0.6092 | 0.6050 | +0.0042 | 288 | +0.028 | FAIL (house better) |
| baseball | 258 | 96 | 0.6537 | 0.6599 | -0.0061 | 6 | +0.157 | collecting |
| baseball | 256 | 89 | 0.5997 | 0.5793 | +0.0203 | 0 | +0.000 | collecting |
| baseball | 251 | 56 | 0.6874 | 0.6874 | -0.0000 | 0 | +0.000 | collecting |

## Day 48 — 2026-11-05 01:54 UTC
Run: OK | snapshot 5638 outcomes / 104 events | failed steps: none
Graded outcomes to date: 108095

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 46832 | 0.6474 | 0.6474 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 23493 | 0.6496 | 0.6493 | +0.0003 | 266 | +0.131 | FAIL (house better) |
| basketball | 227 | 11230 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 8608 | 0.6871 | 0.6873 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6889 | 0.6277 | 0.6276 | +0.0002 | 1119 | +0.057 | FAIL (house better) |
| football | 166 | 5249 | 0.6502 | 0.6483 | +0.0019 | 193 | -0.193 | FAIL (house better) |
| football | 900301 | 2184 | 0.6525 | 0.6299 | +0.0226 | 334 | -0.008 | FAIL (house better) |
| basketball | 219 | 1861 | 0.6616 | 0.6654 | -0.0038 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1508 | 0.6106 | 0.6075 | +0.0031 | 293 | +0.038 | FAIL (house better) |
| baseball | 258 | 96 | 0.6537 | 0.6599 | -0.0061 | 6 | +0.157 | collecting |
| baseball | 256 | 89 | 0.5997 | 0.5793 | +0.0203 | 0 | +0.000 | collecting |
| baseball | 251 | 56 | 0.6874 | 0.6874 | -0.0000 | 0 | +0.000 | collecting |

## Day 49 — 2026-11-05 18:40 UTC
Run: OK | snapshot 5638 outcomes / 104 events | failed steps: none
Graded outcomes to date: 110569

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 48050 | 0.6463 | 0.6463 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 24282 | 0.6489 | 0.6486 | +0.0003 | 266 | +0.131 | FAIL (house better) |
| basketball | 227 | 11402 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 8762 | 0.6871 | 0.6872 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 6943 | 0.6277 | 0.6277 | +0.0000 | 1129 | +0.059 | FAIL (house better) |
| football | 166 | 5273 | 0.6502 | 0.6486 | +0.0016 | 197 | -0.168 | FAIL (house better) |
| football | 900301 | 2204 | 0.6521 | 0.6299 | +0.0223 | 335 | -0.002 | FAIL (house better) |
| basketball | 219 | 1900 | 0.6608 | 0.6646 | -0.0038 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1512 | 0.6117 | 0.6078 | +0.0040 | 295 | +0.037 | FAIL (house better) |
| baseball | 258 | 96 | 0.6537 | 0.6599 | -0.0061 | 6 | +0.157 | collecting |
| baseball | 256 | 89 | 0.5997 | 0.5793 | +0.0203 | 0 | +0.000 | collecting |
| baseball | 251 | 56 | 0.6874 | 0.6874 | -0.0000 | 0 | +0.000 | collecting |

## Day 50 — 2026-11-06 01:55 UTC
Run: OK | snapshot 9416 outcomes / 198 events | failed steps: none
Graded outcomes to date: 113181

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 48768 | 0.6466 | 0.6467 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 24679 | 0.6489 | 0.6486 | +0.0003 | 272 | +0.124 | FAIL (house better) |
| basketball | 227 | 11582 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 8910 | 0.6870 | 0.6872 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 7316 | 0.6269 | 0.6251 | +0.0018 | 1209 | +0.044 | FAIL (house better) |
| football | 166 | 5643 | 0.6462 | 0.6451 | +0.0011 | 235 | -0.112 | FAIL (house better) |
| football | 900301 | 2316 | 0.6503 | 0.6251 | +0.0252 | 360 | -0.032 | FAIL (house better) |
| basketball | 219 | 1927 | 0.6600 | 0.6632 | -0.0033 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1799 | 0.6145 | 0.6059 | +0.0086 | 333 | +0.007 | FAIL (house better) |
| baseball | 258 | 96 | 0.6537 | 0.6599 | -0.0061 | 6 | +0.157 | collecting |
| baseball | 256 | 89 | 0.5997 | 0.5793 | +0.0203 | 0 | +0.000 | collecting |
| baseball | 251 | 56 | 0.6874 | 0.6874 | -0.0000 | 0 | +0.000 | collecting |

## Day 51 — 2026-11-06 17:55 UTC
Run: OK | snapshot 9416 outcomes / 198 events | failed steps: none
Graded outcomes to date: 115782

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 50130 | 0.6469 | 0.6468 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 25226 | 0.6494 | 0.6491 | +0.0003 | 274 | +0.127 | FAIL (house better) |
| basketball | 227 | 11890 | 0.6880 | 0.6882 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 9158 | 0.6874 | 0.6876 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 7360 | 0.6269 | 0.6251 | +0.0017 | 1215 | +0.044 | FAIL (house better) |
| football | 166 | 5663 | 0.6458 | 0.6447 | +0.0011 | 239 | -0.120 | FAIL (house better) |
| football | 900301 | 2342 | 0.6496 | 0.6242 | +0.0254 | 362 | -0.037 | FAIL (house better) |
| basketball | 219 | 1965 | 0.6584 | 0.6613 | -0.0028 | 1 | -1.000 | FAIL (picks lose) |
| football | 139 | 1801 | 0.6146 | 0.6059 | +0.0087 | 333 | +0.007 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 52 — 2026-11-07 01:22 UTC
Run: OK | snapshot 2145 outcomes / 98 events | failed steps: none
Graded outcomes to date: 118716

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 51402 | 0.6479 | 0.6478 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 25799 | 0.6508 | 0.6506 | +0.0002 | 278 | +0.139 | FAIL (house better) |
| basketball | 227 | 12306 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 9522 | 0.6870 | 0.6872 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 7486 | 0.6266 | 0.6256 | +0.0010 | 1230 | +0.053 | FAIL (house better) |
| football | 166 | 5723 | 0.6465 | 0.6459 | +0.0006 | 243 | -0.102 | FAIL (house better) |
| football | 900301 | 2398 | 0.6469 | 0.6222 | +0.0247 | 374 | -0.032 | FAIL (house better) |
| basketball | 219 | 2032 | 0.6570 | 0.6591 | -0.0020 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1801 | 0.6146 | 0.6059 | +0.0087 | 333 | +0.007 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 53 — 2026-11-07 16:51 UTC
Run: OK | snapshot 2145 outcomes / 98 events | failed steps: none
Graded outcomes to date: 121791

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 52690 | 0.6479 | 0.6479 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 26418 | 0.6504 | 0.6501 | +0.0003 | 278 | +0.139 | FAIL (house better) |
| basketball | 227 | 12656 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 9842 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 7698 | 0.6282 | 0.6262 | +0.0020 | 1263 | +0.047 | FAIL (house better) |
| football | 166 | 5885 | 0.6473 | 0.6464 | +0.0008 | 248 | -0.112 | FAIL (house better) |
| football | 900301 | 2452 | 0.6450 | 0.6212 | +0.0238 | 383 | -0.033 | FAIL (house better) |
| basketball | 219 | 2076 | 0.6544 | 0.6559 | -0.0015 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1827 | 0.6131 | 0.6056 | +0.0075 | 342 | +0.020 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 54 — 2026-11-08 01:03 UTC
Run: OK | snapshot 5235 outcomes / 115 events | failed steps: none
Graded outcomes to date: 122584

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 52690 | 0.6479 | 0.6479 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 26418 | 0.6504 | 0.6501 | +0.0003 | 278 | +0.139 | FAIL (house better) |
| basketball | 227 | 12656 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 9842 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8089 | 0.6246 | 0.6250 | -0.0004 | 1336 | +0.054 | **PASS** |
| football | 166 | 6097 | 0.6465 | 0.6457 | +0.0009 | 252 | -0.117 | FAIL (house better) |
| football | 900301 | 2577 | 0.6388 | 0.6208 | +0.0180 | 403 | -0.017 | FAIL (house better) |
| basketball | 219 | 2076 | 0.6544 | 0.6559 | -0.0015 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1892 | 0.6168 | 0.6063 | +0.0105 | 349 | +0.004 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 55 — 2026-11-08 17:02 UTC
Run: OK | snapshot 5235 outcomes / 115 events | failed steps: none
Graded outcomes to date: 124974

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 53368 | 0.6476 | 0.6475 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 26886 | 0.6491 | 0.6488 | +0.0003 | 283 | +0.124 | FAIL (house better) |
| basketball | 227 | 12786 | 0.6880 | 0.6883 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 9962 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8513 | 0.6245 | 0.6245 | -0.0000 | 1396 | +0.040 | **PASS** |
| football | 166 | 6457 | 0.6455 | 0.6447 | +0.0008 | 256 | -0.108 | FAIL (house better) |
| football | 900301 | 2700 | 0.6345 | 0.6160 | +0.0185 | 417 | -0.019 | FAIL (house better) |
| basketball | 219 | 2094 | 0.6539 | 0.6554 | -0.0015 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1961 | 0.6227 | 0.6080 | +0.0146 | 357 | -0.019 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 56 — 2026-11-09 00:14 UTC
Run: OK | snapshot 5235 outcomes / 115 events | failed steps: none
Graded outcomes to date: 127306

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 54238 | 0.6471 | 0.6471 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 27527 | 0.6472 | 0.6469 | +0.0003 | 293 | +0.105 | FAIL (house better) |
| basketball | 227 | 12956 | 0.6882 | 0.6884 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 10096 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8755 | 0.6263 | 0.6254 | +0.0009 | 1429 | +0.030 | FAIL (house better) |
| football | 166 | 6619 | 0.6469 | 0.6455 | +0.0014 | 264 | -0.117 | FAIL (house better) |
| football | 900301 | 2782 | 0.6355 | 0.6162 | +0.0193 | 433 | -0.032 | FAIL (house better) |
| basketball | 219 | 2123 | 0.6520 | 0.6534 | -0.0014 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1963 | 0.6232 | 0.6081 | +0.0151 | 358 | -0.022 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 57 — 2026-11-09 01:23 UTC
Run: OK | snapshot 4168 outcomes / 66 events | failed steps: none
Graded outcomes to date: 127318

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 54238 | 0.6471 | 0.6471 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 27527 | 0.6472 | 0.6469 | +0.0003 | 293 | +0.105 | FAIL (house better) |
| basketball | 227 | 12956 | 0.6882 | 0.6884 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 10096 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8755 | 0.6263 | 0.6254 | +0.0009 | 1429 | +0.030 | FAIL (house better) |
| football | 166 | 6631 | 0.6469 | 0.6455 | +0.0014 | 265 | -0.113 | FAIL (house better) |
| football | 900301 | 2782 | 0.6355 | 0.6162 | +0.0193 | 433 | -0.032 | FAIL (house better) |
| basketball | 219 | 2123 | 0.6520 | 0.6534 | -0.0014 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1963 | 0.6232 | 0.6081 | +0.0151 | 358 | -0.022 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 58 — 2026-11-09 21:35 UTC
Run: OK | snapshot 4168 outcomes / 66 events | failed steps: none
Graded outcomes to date: 129524

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 55292 | 0.6469 | 0.6468 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 28047 | 0.6469 | 0.6464 | +0.0005 | 294 | +0.111 | FAIL (house better) |
| basketball | 227 | 13206 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 10262 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8845 | 0.6278 | 0.6264 | +0.0014 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6673 | 0.6468 | 0.6458 | +0.0011 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2816 | 0.6367 | 0.6178 | +0.0189 | 435 | -0.037 | FAIL (house better) |
| basketball | 219 | 2165 | 0.6512 | 0.6523 | -0.0010 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 59 — 2026-11-10 04:06 UTC
Run: OK | snapshot 6555 outcomes / 103 events | failed steps: none
Graded outcomes to date: 131022

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 56084 | 0.6470 | 0.6470 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 28383 | 0.6468 | 0.6462 | +0.0005 | 295 | +0.107 | FAIL (house better) |
| basketball | 227 | 13388 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 10390 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8865 | 0.6278 | 0.6263 | +0.0015 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6687 | 0.6469 | 0.6459 | +0.0010 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2822 | 0.6363 | 0.6175 | +0.0188 | 435 | -0.037 | FAIL (house better) |
| basketball | 219 | 2185 | 0.6513 | 0.6524 | -0.0011 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 60 — 2026-11-10 18:48 UTC
Run: OK | snapshot 6555 outcomes / 103 events | failed steps: none
Graded outcomes to date: 132024

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 56586 | 0.6473 | 0.6473 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 28597 | 0.6471 | 0.6465 | +0.0005 | 296 | +0.103 | FAIL (house better) |
| basketball | 227 | 13528 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 10520 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8865 | 0.6278 | 0.6263 | +0.0015 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6687 | 0.6469 | 0.6459 | +0.0010 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2822 | 0.6363 | 0.6175 | +0.0188 | 435 | -0.037 | FAIL (house better) |
| basketball | 219 | 2201 | 0.6501 | 0.6511 | -0.0011 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 61 — 2026-11-11 01:44 UTC
Run: OK | snapshot 7845 outcomes / 116 events | failed steps: none
Graded outcomes to date: 133830

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 57498 | 0.6465 | 0.6464 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 29108 | 0.6461 | 0.6454 | +0.0007 | 313 | +0.087 | FAIL (house better) |
| basketball | 227 | 13728 | 0.6882 | 0.6884 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 10672 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8865 | 0.6278 | 0.6263 | +0.0015 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6687 | 0.6469 | 0.6459 | +0.0010 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2822 | 0.6363 | 0.6175 | +0.0188 | 435 | -0.037 | FAIL (house better) |
| basketball | 219 | 2232 | 0.6485 | 0.6493 | -0.0008 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 62 — 2026-11-11 18:44 UTC
Run: OK | snapshot 7845 outcomes / 116 events | failed steps: none
Graded outcomes to date: 137974

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 59806 | 0.6469 | 0.6468 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 30112 | 0.6474 | 0.6466 | +0.0008 | 316 | +0.086 | FAIL (house better) |
| basketball | 227 | 14148 | 0.6881 | 0.6883 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 11018 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8865 | 0.6278 | 0.6263 | +0.0015 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6687 | 0.6469 | 0.6459 | +0.0010 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2822 | 0.6363 | 0.6175 | +0.0188 | 435 | -0.037 | FAIL (house better) |
| basketball | 219 | 2298 | 0.6479 | 0.6484 | -0.0006 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 63 — 2026-11-12 02:51 UTC
Run: OK | snapshot 5572 outcomes / 88 events | failed steps: none
Graded outcomes to date: 141348

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 61432 | 0.6475 | 0.6474 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 30888 | 0.6471 | 0.6463 | +0.0008 | 323 | +0.080 | FAIL (house better) |
| basketball | 227 | 14650 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 11400 | 0.6867 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8865 | 0.6278 | 0.6263 | +0.0015 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6693 | 0.6467 | 0.6458 | +0.0009 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2822 | 0.6363 | 0.6175 | +0.0188 | 435 | -0.037 | FAIL (house better) |
| basketball | 219 | 2380 | 0.6461 | 0.6462 | -0.0000 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 64 — 2026-11-12 19:02 UTC
Run: OK | snapshot 5572 outcomes / 88 events | failed steps: none
Graded outcomes to date: 143533

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 62528 | 0.6466 | 0.6465 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 31445 | 0.6469 | 0.6461 | +0.0008 | 323 | +0.080 | FAIL (house better) |
| basketball | 227 | 14924 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 11600 | 0.6866 | 0.6868 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8871 | 0.6278 | 0.6263 | +0.0015 | 1432 | +0.028 | FAIL (house better) |
| football | 166 | 6693 | 0.6467 | 0.6458 | +0.0009 | 270 | -0.096 | FAIL (house better) |
| football | 900301 | 2828 | 0.6371 | 0.6178 | +0.0193 | 438 | -0.043 | FAIL (house better) |
| basketball | 219 | 2426 | 0.6461 | 0.6460 | +0.0001 | 2 | -1.000 | FAIL (house better) |
| football | 139 | 1971 | 0.6228 | 0.6078 | +0.0149 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 65 — 2026-11-13 02:27 UTC
Run: OK | snapshot 11009 outcomes / 199 events | failed steps: none
Graded outcomes to date: 145790

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 63548 | 0.6462 | 0.6462 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 31950 | 0.6473 | 0.6466 | +0.0006 | 326 | +0.093 | FAIL (house better) |
| basketball | 227 | 15174 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 11798 | 0.6864 | 0.6865 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8949 | 0.6284 | 0.6261 | +0.0023 | 1450 | +0.026 | FAIL (house better) |
| football | 166 | 6785 | 0.6480 | 0.6468 | +0.0011 | 282 | -0.109 | FAIL (house better) |
| football | 900301 | 2868 | 0.6388 | 0.6175 | +0.0214 | 448 | -0.044 | FAIL (house better) |
| basketball | 219 | 2468 | 0.6439 | 0.6436 | +0.0002 | 2 | -1.000 | FAIL (house better) |
| football | 139 | 2003 | 0.6235 | 0.6084 | +0.0151 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 98 | 0.6542 | 0.6616 | -0.0074 | 6 | +0.157 | collecting |
| baseball | 256 | 91 | 0.6073 | 0.5880 | +0.0193 | 0 | +0.000 | collecting |
| baseball | 251 | 58 | 0.6846 | 0.6843 | +0.0003 | 0 | +0.000 | collecting |

## Day 66 — 2026-11-13 18:49 UTC
Run: OK | snapshot 11009 outcomes / 199 events | failed steps: none
Graded outcomes to date: 148481

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 64924 | 0.6462 | 0.6462 | +0.0001 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 32507 | 0.6476 | 0.6471 | +0.0005 | 328 | +0.104 | FAIL (house better) |
| basketball | 227 | 15552 | 0.6886 | 0.6889 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 12098 | 0.6866 | 0.6867 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 8957 | 0.6287 | 0.6263 | +0.0024 | 1450 | +0.026 | FAIL (house better) |
| football | 166 | 6787 | 0.6481 | 0.6468 | +0.0012 | 283 | -0.112 | FAIL (house better) |
| football | 900301 | 2872 | 0.6386 | 0.6173 | +0.0212 | 448 | -0.044 | FAIL (house better) |
| basketball | 219 | 2522 | 0.6433 | 0.6432 | +0.0001 | 2 | -1.000 | FAIL (house better) |
| football | 139 | 2003 | 0.6235 | 0.6084 | +0.0151 | 362 | -0.023 | FAIL (house better) |
| baseball | 258 | 102 | 0.6564 | 0.6607 | -0.0044 | 6 | +0.157 | collecting |
| baseball | 256 | 95 | 0.6103 | 0.5876 | +0.0227 | 1 | -1.000 | collecting |
| baseball | 251 | 62 | 0.6647 | 0.6631 | +0.0015 | 0 | +0.000 | collecting |

## Day 67 — 2026-11-14 02:11 UTC
Run: OK | snapshot 16504 outcomes / 298 events | failed steps: none
Graded outcomes to date: 153560

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 67390 | 0.6460 | 0.6460 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 33494 | 0.6480 | 0.6475 | +0.0004 | 338 | +0.113 | FAIL (house better) |
| basketball | 227 | 16254 | 0.6885 | 0.6888 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 12626 | 0.6870 | 0.6871 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 9055 | 0.6308 | 0.6267 | +0.0041 | 1468 | +0.019 | FAIL (house better) |
| football | 166 | 6893 | 0.6500 | 0.6480 | +0.0020 | 290 | -0.134 | FAIL (house better) |
| football | 900301 | 2920 | 0.6419 | 0.6185 | +0.0234 | 465 | -0.050 | FAIL (house better) |
| basketball | 219 | 2630 | 0.6457 | 0.6460 | -0.0003 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 2039 | 0.6248 | 0.6122 | +0.0126 | 368 | -0.007 | FAIL (house better) |
| baseball | 258 | 102 | 0.6564 | 0.6607 | -0.0044 | 6 | +0.157 | collecting |
| baseball | 256 | 95 | 0.6103 | 0.5876 | +0.0227 | 1 | -1.000 | collecting |
| baseball | 251 | 62 | 0.6647 | 0.6631 | +0.0015 | 0 | +0.000 | collecting |

## Day 68 — 2026-11-14 17:21 UTC
Run: OK | snapshot 16504 outcomes / 298 events | failed steps: none
Graded outcomes to date: 159162

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 70182 | 0.6464 | 0.6464 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 34798 | 0.6481 | 0.6476 | +0.0005 | 344 | +0.111 | FAIL (house better) |
| basketball | 227 | 17004 | 0.6885 | 0.6888 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 13214 | 0.6865 | 0.6865 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9071 | 0.6307 | 0.6265 | +0.0041 | 1468 | +0.019 | FAIL (house better) |
| football | 166 | 6925 | 0.6503 | 0.6482 | +0.0021 | 291 | -0.137 | FAIL (house better) |
| football | 900301 | 2924 | 0.6414 | 0.6180 | +0.0234 | 465 | -0.050 | FAIL (house better) |
| basketball | 219 | 2736 | 0.6461 | 0.6465 | -0.0005 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 2039 | 0.6248 | 0.6122 | +0.0126 | 368 | -0.007 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 69 — 2026-11-15 01:45 UTC
Run: OK | snapshot 13598 outcomes / 212 events | failed steps: none
Graded outcomes to date: 168238

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 74456 | 0.6461 | 0.6462 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 36656 | 0.6477 | 0.6471 | +0.0006 | 363 | +0.097 | FAIL (house better) |
| basketball | 227 | 18236 | 0.6883 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 14150 | 0.6863 | 0.6863 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 9333 | 0.6307 | 0.6268 | +0.0038 | 1502 | +0.020 | FAIL (house better) |
| football | 166 | 7091 | 0.6514 | 0.6490 | +0.0025 | 297 | -0.139 | FAIL (house better) |
| football | 900301 | 3010 | 0.6410 | 0.6183 | +0.0226 | 474 | -0.047 | FAIL (house better) |
| basketball | 219 | 2940 | 0.6465 | 0.6470 | -0.0005 | 2 | -1.000 | FAIL (picks lose) |
| football | 139 | 2097 | 0.6285 | 0.6162 | +0.0123 | 378 | -0.003 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 70 — 2026-11-15 17:59 UTC
Run: OK | snapshot 13598 outcomes / 212 events | failed steps: none
Graded outcomes to date: 172338

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 76522 | 0.6463 | 0.6464 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 37587 | 0.6475 | 0.6469 | +0.0005 | 368 | +0.097 | FAIL (house better) |
| basketball | 227 | 18784 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 14528 | 0.6864 | 0.6864 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9377 | 0.6307 | 0.6268 | +0.0038 | 1513 | +0.018 | FAIL (house better) |
| football | 166 | 7117 | 0.6510 | 0.6486 | +0.0024 | 297 | -0.139 | FAIL (house better) |
| basketball | 219 | 3029 | 0.6462 | 0.6469 | -0.0007 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3024 | 0.6400 | 0.6172 | +0.0228 | 476 | -0.051 | FAIL (house better) |
| football | 139 | 2101 | 0.6287 | 0.6163 | +0.0124 | 380 | -0.003 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 71 — 2026-11-16 01:48 UTC
Run: OK | snapshot 3743 outcomes / 65 events | failed steps: none
Graded outcomes to date: 180108

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 80326 | 0.6466 | 0.6467 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 39275 | 0.6480 | 0.6477 | +0.0004 | 381 | +0.081 | FAIL (house better) |
| basketball | 227 | 19902 | 0.6883 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 15328 | 0.6863 | 0.6862 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9447 | 0.6310 | 0.6265 | +0.0044 | 1530 | +0.015 | FAIL (house better) |
| football | 166 | 7177 | 0.6513 | 0.6486 | +0.0027 | 298 | -0.142 | FAIL (house better) |
| basketball | 219 | 3206 | 0.6445 | 0.6449 | -0.0004 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3046 | 0.6405 | 0.6176 | +0.0229 | 481 | -0.048 | FAIL (house better) |
| football | 139 | 2132 | 0.6272 | 0.6162 | +0.0110 | 385 | +0.009 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 72 — 2026-11-16 21:15 UTC
Run: OK | snapshot 3743 outcomes / 65 events | failed steps: none
Graded outcomes to date: 181441

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 80968 | 0.6465 | 0.6465 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 39554 | 0.6483 | 0.6479 | +0.0004 | 383 | +0.083 | FAIL (house better) |
| basketball | 227 | 20046 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 15458 | 0.6862 | 0.6862 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9503 | 0.6321 | 0.6270 | +0.0052 | 1537 | +0.011 | FAIL (house better) |
| football | 166 | 7227 | 0.6518 | 0.6491 | +0.0028 | 304 | -0.150 | FAIL (house better) |
| basketball | 219 | 3220 | 0.6442 | 0.6445 | -0.0003 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3064 | 0.6395 | 0.6171 | +0.0224 | 487 | -0.044 | FAIL (house better) |
| football | 139 | 2132 | 0.6272 | 0.6162 | +0.0110 | 385 | +0.009 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 73 — 2026-11-17 04:38 UTC
Run: OK | snapshot 8512 outcomes / 137 events | failed steps: none
Graded outcomes to date: 183467

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 81980 | 0.6466 | 0.6467 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 39979 | 0.6485 | 0.6481 | +0.0004 | 383 | +0.083 | FAIL (house better) |
| basketball | 227 | 20250 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 15620 | 0.6862 | 0.6862 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9577 | 0.6315 | 0.6266 | +0.0050 | 1545 | +0.012 | FAIL (house better) |
| football | 166 | 7289 | 0.6513 | 0.6485 | +0.0028 | 307 | -0.153 | FAIL (house better) |
| basketball | 219 | 3252 | 0.6449 | 0.6454 | -0.0005 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3096 | 0.6387 | 0.6169 | +0.0218 | 492 | -0.038 | FAIL (house better) |
| football | 139 | 2155 | 0.6268 | 0.6159 | +0.0109 | 385 | +0.009 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 74 — 2026-11-17 20:32 UTC
Run: OK | snapshot 8512 outcomes / 137 events | failed steps: none
Graded outcomes to date: 184388

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 82408 | 0.6468 | 0.6468 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 40198 | 0.6481 | 0.6477 | +0.0004 | 386 | +0.074 | FAIL (house better) |
| basketball | 227 | 20392 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 15732 | 0.6862 | 0.6862 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9577 | 0.6315 | 0.6266 | +0.0050 | 1545 | +0.012 | FAIL (house better) |
| football | 166 | 7289 | 0.6513 | 0.6485 | +0.0028 | 307 | -0.153 | FAIL (house better) |
| basketball | 219 | 3272 | 0.6456 | 0.6462 | -0.0006 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3096 | 0.6387 | 0.6169 | +0.0218 | 492 | -0.038 | FAIL (house better) |
| football | 139 | 2155 | 0.6268 | 0.6159 | +0.0109 | 385 | +0.009 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 75 — 2026-11-18 03:34 UTC
Run: OK | snapshot 8228 outcomes / 115 events | failed steps: none
Graded outcomes to date: 189018

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 84732 | 0.6474 | 0.6474 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 41281 | 0.6483 | 0.6479 | +0.0004 | 398 | +0.065 | FAIL (house better) |
| basketball | 227 | 20906 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 16126 | 0.6862 | 0.6862 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9643 | 0.6312 | 0.6265 | +0.0047 | 1553 | +0.013 | FAIL (house better) |
| football | 166 | 7363 | 0.6507 | 0.6481 | +0.0026 | 307 | -0.153 | FAIL (house better) |
| basketball | 219 | 3359 | 0.6462 | 0.6472 | -0.0010 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3120 | 0.6388 | 0.6168 | +0.0220 | 497 | -0.038 | FAIL (house better) |
| football | 139 | 2219 | 0.6270 | 0.6144 | +0.0126 | 397 | -0.003 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 76 — 2026-11-18 19:43 UTC
Run: OK | snapshot 8228 outcomes / 115 events | failed steps: none
Graded outcomes to date: 192295

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 86558 | 0.6473 | 0.6474 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 42088 | 0.6480 | 0.6475 | +0.0005 | 401 | +0.057 | FAIL (house better) |
| basketball | 227 | 21236 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 16386 | 0.6863 | 0.6863 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 9643 | 0.6312 | 0.6265 | +0.0047 | 1553 | +0.013 | FAIL (house better) |
| football | 166 | 7363 | 0.6507 | 0.6481 | +0.0026 | 307 | -0.153 | FAIL (house better) |
| basketball | 219 | 3413 | 0.6456 | 0.6464 | -0.0008 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3120 | 0.6388 | 0.6168 | +0.0220 | 497 | -0.038 | FAIL (house better) |
| football | 139 | 2219 | 0.6270 | 0.6144 | +0.0126 | 397 | -0.003 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 77 — 2026-11-19 03:12 UTC
Run: OK | snapshot 4973 outcomes / 81 events | failed steps: none
Graded outcomes to date: 195313

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 88056 | 0.6477 | 0.6478 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 42917 | 0.6475 | 0.6469 | +0.0006 | 416 | +0.067 | FAIL (house better) |
| basketball | 227 | 21542 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 16612 | 0.6862 | 0.6862 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 9691 | 0.6309 | 0.6265 | +0.0044 | 1560 | +0.016 | FAIL (house better) |
| football | 166 | 7405 | 0.6502 | 0.6482 | +0.0020 | 314 | -0.131 | FAIL (house better) |
| basketball | 219 | 3464 | 0.6463 | 0.6469 | -0.0006 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3130 | 0.6382 | 0.6163 | +0.0220 | 497 | -0.038 | FAIL (house better) |
| football | 139 | 2227 | 0.6277 | 0.6145 | +0.0132 | 398 | -0.006 | FAIL (house better) |
| baseball | 258 | 106 | 0.6580 | 0.6608 | -0.0028 | 6 | +0.157 | collecting |
| baseball | 256 | 99 | 0.6203 | 0.5981 | +0.0222 | 1 | -1.000 | collecting |
| baseball | 251 | 64 | 0.6635 | 0.6618 | +0.0017 | 0 | +0.000 | collecting |

## Day 78 — 2026-11-19 19:50 UTC
Run: OK | snapshot 4973 outcomes / 81 events | failed steps: none
Graded outcomes to date: 198405

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 89666 | 0.6478 | 0.6478 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 43761 | 0.6476 | 0.6470 | +0.0006 | 416 | +0.067 | FAIL (house better) |
| basketball | 227 | 21830 | 0.6882 | 0.6885 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 16856 | 0.6860 | 0.6861 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 9711 | 0.6309 | 0.6264 | +0.0045 | 1563 | +0.014 | FAIL (house better) |
| football | 166 | 7425 | 0.6500 | 0.6481 | +0.0019 | 314 | -0.131 | FAIL (house better) |
| basketball | 219 | 3516 | 0.6474 | 0.6480 | -0.0006 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3134 | 0.6386 | 0.6170 | +0.0216 | 498 | -0.035 | FAIL (house better) |
| football | 139 | 2231 | 0.6274 | 0.6146 | +0.0127 | 400 | -0.001 | FAIL (house better) |
| baseball | 258 | 108 | 0.6584 | 0.6613 | -0.0029 | 6 | +0.157 | collecting |
| baseball | 256 | 101 | 0.6188 | 0.5985 | +0.0202 | 1 | -1.000 | collecting |
| baseball | 251 | 66 | 0.6700 | 0.6689 | +0.0012 | 0 | +0.000 | collecting |

## Day 79 — 2026-11-20 03:07 UTC
Run: OK | snapshot 10278 outcomes / 219 events | failed steps: none
Graded outcomes to date: 200234

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 90544 | 0.6476 | 0.6477 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 44217 | 0.6475 | 0.6468 | +0.0007 | 423 | +0.065 | FAIL (house better) |
| basketball | 227 | 22040 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 17022 | 0.6859 | 0.6859 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 9755 | 0.6311 | 0.6267 | +0.0044 | 1563 | +0.014 | FAIL (house better) |
| football | 166 | 7445 | 0.6502 | 0.6483 | +0.0019 | 314 | -0.131 | FAIL (house better) |
| basketball | 219 | 3553 | 0.6475 | 0.6483 | -0.0008 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3148 | 0.6395 | 0.6180 | +0.0215 | 498 | -0.035 | FAIL (house better) |
| football | 139 | 2235 | 0.6280 | 0.6149 | +0.0131 | 401 | -0.004 | FAIL (house better) |
| baseball | 258 | 108 | 0.6584 | 0.6613 | -0.0029 | 6 | +0.157 | collecting |
| baseball | 256 | 101 | 0.6188 | 0.5985 | +0.0202 | 1 | -1.000 | collecting |
| baseball | 251 | 66 | 0.6700 | 0.6689 | +0.0012 | 0 | +0.000 | collecting |

## Day 80 — 2026-11-20 19:36 UTC
Run: OK | snapshot 10278 outcomes / 219 events | failed steps: none
Graded outcomes to date: 202816

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 91754 | 0.6473 | 0.6473 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 44671 | 0.6477 | 0.6470 | +0.0007 | 423 | +0.065 | FAIL (house better) |
| basketball | 227 | 22412 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 17306 | 0.6859 | 0.6859 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9849 | 0.6310 | 0.6270 | +0.0040 | 1579 | +0.020 | FAIL (house better) |
| football | 166 | 7513 | 0.6497 | 0.6483 | +0.0014 | 324 | -0.101 | FAIL (house better) |
| basketball | 219 | 3603 | 0.6484 | 0.6494 | -0.0009 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3184 | 0.6399 | 0.6187 | +0.0212 | 504 | -0.037 | FAIL (house better) |
| football | 139 | 2243 | 0.6286 | 0.6160 | +0.0126 | 401 | -0.004 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 81 — 2026-11-21 20:49 UTC
Run: OK | snapshot 10278 outcomes / 219 events | failed steps: none
Pipeline steps: form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 202816

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 91754 | 0.6473 | 0.6473 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 44671 | 0.6477 | 0.6470 | +0.0007 | 423 | +0.065 | FAIL (house better) |
| basketball | 227 | 22412 | 0.6883 | 0.6886 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 17306 | 0.6859 | 0.6859 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 9849 | 0.6310 | 0.6270 | +0.0040 | 1579 | +0.020 | FAIL (house better) |
| football | 166 | 7513 | 0.6497 | 0.6483 | +0.0014 | 324 | -0.101 | FAIL (house better) |
| basketball | 219 | 3603 | 0.6484 | 0.6494 | -0.0009 | 3 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3184 | 0.6399 | 0.6187 | +0.0212 | 504 | -0.037 | FAIL (house better) |
| football | 139 | 2243 | 0.6286 | 0.6160 | +0.0126 | 401 | -0.004 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 82 — 2026-11-21 21:43 UTC
Run: OK | snapshot 10278 outcomes / 219 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 209519

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 94686 | 0.6478 | 0.6478 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 46050 | 0.6470 | 0.6465 | +0.0006 | 427 | +0.062 | FAIL (house better) |
| basketball | 227 | 23336 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 17992 | 0.6860 | 0.6860 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 10207 | 0.6318 | 0.6266 | +0.0053 | 1633 | +0.017 | FAIL (house better) |
| football | 166 | 7663 | 0.6500 | 0.6487 | +0.0013 | 329 | -0.115 | FAIL (house better) |
| basketball | 219 | 3765 | 0.6466 | 0.6472 | -0.0007 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3278 | 0.6432 | 0.6230 | +0.0202 | 519 | -0.030 | FAIL (house better) |
| football | 139 | 2261 | 0.6281 | 0.6163 | +0.0118 | 405 | +0.003 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 83 — 2026-11-22 01:48 UTC
Run: OK | snapshot 15721 outcomes / 291 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 209519

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 94686 | 0.6478 | 0.6478 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 46050 | 0.6470 | 0.6465 | +0.0006 | 427 | +0.062 | FAIL (house better) |
| basketball | 227 | 23336 | 0.6884 | 0.6887 | -0.0003 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 17992 | 0.6860 | 0.6860 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 10207 | 0.6318 | 0.6266 | +0.0053 | 1633 | +0.017 | FAIL (house better) |
| football | 166 | 7663 | 0.6500 | 0.6487 | +0.0013 | 329 | -0.115 | FAIL (house better) |
| basketball | 219 | 3765 | 0.6466 | 0.6472 | -0.0007 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3278 | 0.6432 | 0.6230 | +0.0202 | 519 | -0.030 | FAIL (house better) |
| football | 139 | 2261 | 0.6281 | 0.6163 | +0.0118 | 405 | +0.003 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 84 — 2026-11-22 18:33 UTC
Run: OK | snapshot 15721 outcomes / 291 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 214169

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 96614 | 0.6477 | 0.6477 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 46950 | 0.6469 | 0.6464 | +0.0005 | 429 | +0.064 | FAIL (house better) |
| basketball | 227 | 23838 | 0.6880 | 0.6883 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 18366 | 0.6862 | 0.6861 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 10559 | 0.6308 | 0.6248 | +0.0060 | 1694 | +0.010 | FAIL (house better) |
| football | 166 | 7973 | 0.6502 | 0.6496 | +0.0007 | 354 | -0.092 | FAIL (house better) |
| basketball | 219 | 3840 | 0.6455 | 0.6461 | -0.0005 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3384 | 0.6451 | 0.6235 | +0.0217 | 541 | -0.043 | FAIL (house better) |
| football | 139 | 2364 | 0.6316 | 0.6165 | +0.0151 | 431 | -0.012 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 85 — 2026-11-23 02:12 UTC
Run: OK | snapshot 3271 outcomes / 58 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 221695

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 99968 | 0.6474 | 0.6475 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 48491 | 0.6473 | 0.6468 | +0.0005 | 437 | +0.078 | FAIL (house better) |
| basketball | 227 | 24784 | 0.6881 | 0.6884 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 19082 | 0.6859 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 10891 | 0.6317 | 0.6248 | +0.0069 | 1722 | +0.003 | FAIL (house better) |
| football | 166 | 8265 | 0.6494 | 0.6488 | +0.0006 | 369 | -0.089 | FAIL (house better) |
| basketball | 219 | 3991 | 0.6456 | 0.6460 | -0.0005 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3500 | 0.6453 | 0.6241 | +0.0212 | 550 | -0.046 | FAIL (house better) |
| football | 139 | 2442 | 0.6299 | 0.6151 | +0.0148 | 444 | -0.008 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 86 — 2026-11-23 22:41 UTC
Run: OK | snapshot 3271 outcomes / 58 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 223511

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 100764 | 0.6475 | 0.6476 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 48845 | 0.6472 | 0.6467 | +0.0005 | 438 | +0.082 | FAIL (house better) |
| basketball | 227 | 25020 | 0.6880 | 0.6882 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 19252 | 0.6859 | 0.6859 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 10983 | 0.6318 | 0.6247 | +0.0072 | 1733 | -0.001 | FAIL (house better) |
| football | 166 | 8355 | 0.6499 | 0.6490 | +0.0009 | 376 | -0.095 | FAIL (house better) |
| basketball | 219 | 4033 | 0.6454 | 0.6458 | -0.0004 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3532 | 0.6436 | 0.6223 | +0.0213 | 555 | -0.051 | FAIL (house better) |
| football | 139 | 2446 | 0.6302 | 0.6152 | +0.0150 | 446 | -0.008 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 87 — 2026-11-24 05:43 UTC
Run: OK | snapshot 7689 outcomes / 151 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 225344

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 101522 | 0.6475 | 0.6475 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 49315 | 0.6471 | 0.6466 | +0.0005 | 438 | +0.082 | FAIL (house better) |
| basketball | 227 | 25230 | 0.6880 | 0.6882 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 19410 | 0.6859 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 11067 | 0.6313 | 0.6241 | +0.0072 | 1751 | -0.003 | FAIL (house better) |
| football | 166 | 8427 | 0.6493 | 0.6486 | +0.0007 | 384 | -0.092 | FAIL (house better) |
| basketball | 219 | 4066 | 0.6454 | 0.6457 | -0.0003 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3550 | 0.6439 | 0.6226 | +0.0212 | 556 | -0.049 | FAIL (house better) |
| football | 139 | 2476 | 0.6313 | 0.6152 | +0.0162 | 452 | -0.017 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 88 — 2026-11-24 21:14 UTC
Run: OK | snapshot 7689 outcomes / 151 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 226758

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 102124 | 0.6477 | 0.6477 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 49592 | 0.6475 | 0.6469 | +0.0006 | 442 | +0.072 | FAIL (house better) |
| basketball | 227 | 25440 | 0.6880 | 0.6882 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 19594 | 0.6859 | 0.6859 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 11095 | 0.6310 | 0.6241 | +0.0070 | 1754 | -0.002 | FAIL (house better) |
| football | 166 | 8489 | 0.6497 | 0.6490 | +0.0007 | 385 | -0.089 | FAIL (house better) |
| basketball | 219 | 4095 | 0.6461 | 0.6465 | -0.0004 | 4 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3556 | 0.6448 | 0.6228 | +0.0220 | 558 | -0.053 | FAIL (house better) |
| football | 139 | 2492 | 0.6319 | 0.6150 | +0.0169 | 455 | -0.024 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 89 — 2026-11-25 04:47 UTC
Run: OK | snapshot 5625 outcomes / 102 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 231460

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 104212 | 0.6484 | 0.6485 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 50442 | 0.6474 | 0.6468 | +0.0006 | 447 | +0.071 | FAIL (house better) |
| basketball | 227 | 26024 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 19976 | 0.6859 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 11373 | 0.6327 | 0.6261 | +0.0066 | 1821 | +0.004 | FAIL (house better) |
| football | 166 | 8673 | 0.6507 | 0.6500 | +0.0007 | 411 | -0.078 | FAIL (house better) |
| basketball | 219 | 4199 | 0.6471 | 0.6478 | -0.0007 | 5 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3674 | 0.6456 | 0.6228 | +0.0228 | 585 | -0.054 | FAIL (house better) |
| football | 139 | 2606 | 0.6328 | 0.6162 | +0.0166 | 474 | -0.023 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 90 — 2026-11-25 20:38 UTC
Run: OK | snapshot 5625 outcomes / 102 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 232821

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 104810 | 0.6484 | 0.6485 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 50695 | 0.6477 | 0.6471 | +0.0006 | 447 | +0.071 | FAIL (house better) |
| basketball | 227 | 26194 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 20116 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 11447 | 0.6320 | 0.6256 | +0.0064 | 1836 | +0.007 | FAIL (house better) |
| football | 166 | 8753 | 0.6505 | 0.6496 | +0.0009 | 411 | -0.078 | FAIL (house better) |
| basketball | 219 | 4225 | 0.6474 | 0.6481 | -0.0007 | 5 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3692 | 0.6451 | 0.6222 | +0.0229 | 585 | -0.054 | FAIL (house better) |
| football | 139 | 2608 | 0.6331 | 0.6162 | +0.0169 | 475 | -0.025 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 91 — 2026-11-26 04:01 UTC
Run: OK | snapshot 4930 outcomes / 110 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 235897

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 106078 | 0.6487 | 0.6488 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 51301 | 0.6477 | 0.6472 | +0.0006 | 448 | +0.069 | FAIL (house better) |
| basketball | 227 | 26566 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 20402 | 0.6858 | 0.6857 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 11617 | 0.6324 | 0.6267 | +0.0056 | 1861 | +0.012 | FAIL (house better) |
| football | 166 | 8911 | 0.6507 | 0.6500 | +0.0007 | 415 | -0.069 | FAIL (house better) |
| basketball | 219 | 4287 | 0.6476 | 0.6482 | -0.0007 | 5 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3746 | 0.6453 | 0.6221 | +0.0232 | 596 | -0.051 | FAIL (house better) |
| football | 139 | 2708 | 0.6337 | 0.6146 | +0.0191 | 496 | -0.047 | FAIL (house better) |
| baseball | 258 | 110 | 0.6587 | 0.6606 | -0.0018 | 6 | +0.157 | collecting |
| baseball | 256 | 103 | 0.6168 | 0.5967 | +0.0201 | 1 | -1.000 | collecting |
| baseball | 251 | 68 | 0.6749 | 0.6741 | +0.0008 | 0 | +0.000 | collecting |

## Day 92 — 2026-11-26 20:14 UTC
Run: OK | snapshot 4930 outcomes / 110 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 238000

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 107042 | 0.6489 | 0.6490 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 51763 | 0.6479 | 0.6474 | +0.0005 | 453 | +0.069 | FAIL (house better) |
| basketball | 227 | 26834 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 20642 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 11661 | 0.6326 | 0.6267 | +0.0059 | 1865 | +0.010 | FAIL (house better) |
| football | 166 | 8955 | 0.6508 | 0.6500 | +0.0008 | 415 | -0.069 | FAIL (house better) |
| basketball | 219 | 4330 | 0.6475 | 0.6481 | -0.0006 | 7 | -1.000 | FAIL (picks lose) |
| football | 900301 | 3764 | 0.6450 | 0.6218 | +0.0231 | 597 | -0.050 | FAIL (house better) |
| football | 139 | 2716 | 0.6329 | 0.6141 | +0.0188 | 499 | -0.043 | FAIL (house better) |
| baseball | 258 | 114 | 0.6608 | 0.6608 | -0.0001 | 6 | +0.157 | collecting |
| baseball | 256 | 107 | 0.6227 | 0.6020 | +0.0206 | 1 | -1.000 | collecting |
| baseball | 251 | 72 | 0.6810 | 0.6807 | +0.0003 | 0 | +0.000 | collecting |

## Day 93 — 2026-11-27 04:01 UTC
Run: OK | snapshot 7167 outcomes / 170 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 240557

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 107752 | 0.6489 | 0.6489 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 52120 | 0.6482 | 0.6479 | +0.0004 | 464 | +0.080 | FAIL (house better) |
| basketball | 227 | 27032 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 20778 | 0.6859 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 12011 | 0.6342 | 0.6258 | +0.0084 | 1942 | -0.005 | FAIL (house better) |
| football | 166 | 9321 | 0.6496 | 0.6483 | +0.0013 | 427 | -0.069 | FAIL (house better) |
| basketball | 219 | 4370 | 0.6486 | 0.6495 | -0.0009 | 8 | -0.645 | FAIL (picks lose) |
| football | 900301 | 3892 | 0.6446 | 0.6216 | +0.0230 | 626 | -0.039 | FAIL (house better) |
| football | 139 | 2988 | 0.6306 | 0.6102 | +0.0205 | 558 | -0.050 | FAIL (house better) |
| baseball | 258 | 114 | 0.6608 | 0.6608 | -0.0001 | 6 | +0.157 | collecting |
| baseball | 256 | 107 | 0.6227 | 0.6020 | +0.0206 | 1 | -1.000 | collecting |
| baseball | 251 | 72 | 0.6810 | 0.6807 | +0.0003 | 0 | +0.000 | collecting |

## Day 94 — 2026-11-27 20:06 UTC
Run: OK | snapshot 7167 outcomes / 170 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 241686

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 108252 | 0.6491 | 0.6491 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 52284 | 0.6483 | 0.6479 | +0.0004 | 464 | +0.080 | FAIL (house better) |
| basketball | 227 | 27218 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 20908 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 12054 | 0.6340 | 0.6257 | +0.0083 | 1947 | -0.004 | FAIL (house better) |
| football | 166 | 9369 | 0.6495 | 0.6481 | +0.0014 | 427 | -0.069 | FAIL (house better) |
| basketball | 219 | 4400 | 0.6482 | 0.6490 | -0.0008 | 8 | -0.645 | FAIL (picks lose) |
| football | 900301 | 3902 | 0.6442 | 0.6215 | +0.0227 | 629 | -0.035 | FAIL (house better) |
| football | 139 | 2994 | 0.6303 | 0.6099 | +0.0204 | 558 | -0.050 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 95 — 2026-11-28 03:54 UTC
Run: OK | snapshot 10615 outcomes / 290 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 244973

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 109744 | 0.6491 | 0.6492 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 53043 | 0.6484 | 0.6480 | +0.0004 | 479 | +0.073 | FAIL (house better) |
| basketball | 227 | 27474 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 21114 | 0.6858 | 0.6857 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 12270 | 0.6331 | 0.6253 | +0.0078 | 1980 | -0.003 | FAIL (house better) |
| football | 166 | 9561 | 0.6485 | 0.6474 | +0.0011 | 439 | -0.057 | FAIL (house better) |
| basketball | 219 | 4466 | 0.6480 | 0.6488 | -0.0008 | 8 | -0.645 | FAIL (picks lose) |
| football | 900301 | 3950 | 0.6437 | 0.6216 | +0.0221 | 632 | -0.036 | FAIL (house better) |
| football | 139 | 3046 | 0.6297 | 0.6095 | +0.0202 | 560 | -0.054 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 96 — 2026-11-28 19:04 UTC
Run: OK | snapshot 10615 outcomes / 290 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 248467

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 110706 | 0.6491 | 0.6491 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 53572 | 0.6477 | 0.6473 | +0.0004 | 483 | +0.070 | FAIL (house better) |
| basketball | 227 | 27728 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 21326 | 0.6857 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 12981 | 0.6343 | 0.6253 | +0.0090 | 2092 | -0.015 | FAIL (house better) |
| football | 166 | 9971 | 0.6505 | 0.6485 | +0.0021 | 459 | -0.061 | FAIL (house better) |
| basketball | 219 | 4516 | 0.6477 | 0.6485 | -0.0008 | 8 | -0.645 | FAIL (picks lose) |
| football | 900301 | 4178 | 0.6458 | 0.6244 | +0.0214 | 664 | -0.038 | FAIL (house better) |
| football | 139 | 3184 | 0.6249 | 0.6058 | +0.0190 | 581 | -0.048 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 97 — 2026-11-29 02:55 UTC
Run: OK | snapshot 11290 outcomes / 258 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 253010

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 112670 | 0.6497 | 0.6498 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 54289 | 0.6482 | 0.6478 | +0.0004 | 483 | +0.070 | FAIL (house better) |
| basketball | 227 | 28218 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 21694 | 0.6857 | 0.6857 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 13347 | 0.6360 | 0.6255 | +0.0105 | 2149 | -0.022 | FAIL (house better) |
| football | 166 | 10287 | 0.6510 | 0.6490 | +0.0020 | 470 | -0.058 | FAIL (house better) |
| basketball | 219 | 4620 | 0.6477 | 0.6484 | -0.0007 | 8 | -0.645 | FAIL (picks lose) |
| football | 900301 | 4298 | 0.6498 | 0.6276 | +0.0222 | 677 | -0.044 | FAIL (house better) |
| football | 139 | 3282 | 0.6275 | 0.6076 | +0.0200 | 595 | -0.053 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 98 — 2026-11-29 19:20 UTC
Run: OK | snapshot 11290 outcomes / 258 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 256408

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 113582 | 0.6497 | 0.6497 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 54711 | 0.6481 | 0.6477 | +0.0004 | 489 | +0.068 | FAIL (house better) |
| basketball | 227 | 28528 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 21960 | 0.6858 | 0.6857 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 13967 | 0.6352 | 0.6246 | +0.0106 | 2225 | -0.024 | FAIL (house better) |
| football | 166 | 10839 | 0.6502 | 0.6478 | +0.0024 | 490 | -0.052 | FAIL (house better) |
| basketball | 219 | 4672 | 0.6472 | 0.6478 | -0.0006 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4462 | 0.6493 | 0.6275 | +0.0218 | 703 | -0.044 | FAIL (house better) |
| football | 139 | 3382 | 0.6267 | 0.6069 | +0.0198 | 616 | -0.059 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 99 — 2026-11-30 03:10 UTC
Run: OK | snapshot 1924 outcomes / 41 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 261673

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 115840 | 0.6498 | 0.6499 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 55791 | 0.6486 | 0.6483 | +0.0003 | 501 | +0.070 | FAIL (house better) |
| basketball | 227 | 29082 | 0.6878 | 0.6879 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 22402 | 0.6856 | 0.6855 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14314 | 0.6355 | 0.6248 | +0.0106 | 2251 | -0.023 | FAIL (house better) |
| football | 166 | 11097 | 0.6508 | 0.6483 | +0.0025 | 503 | -0.076 | FAIL (house better) |
| basketball | 219 | 4787 | 0.6482 | 0.6489 | -0.0007 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4591 | 0.6471 | 0.6260 | +0.0211 | 718 | -0.038 | FAIL (house better) |
| football | 139 | 3464 | 0.6251 | 0.6049 | +0.0202 | 626 | -0.059 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 100 — 2026-12-01 00:08 UTC
Run: OK | snapshot 1924 outcomes / 41 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 262996

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 116318 | 0.6499 | 0.6499 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 56125 | 0.6485 | 0.6483 | +0.0003 | 515 | +0.072 | FAIL (house better) |
| basketball | 227 | 29184 | 0.6877 | 0.6879 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 22484 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14436 | 0.6359 | 0.6249 | +0.0109 | 2261 | -0.024 | FAIL (house better) |
| football | 166 | 11217 | 0.6513 | 0.6487 | +0.0026 | 504 | -0.078 | FAIL (house better) |
| basketball | 219 | 4803 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4635 | 0.6510 | 0.6273 | +0.0238 | 722 | -0.043 | FAIL (house better) |
| football | 139 | 3489 | 0.6234 | 0.6035 | +0.0199 | 632 | -0.058 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 101 — 2026-12-01 10:26 UTC
Run: OK | snapshot 4881 outcomes / 110 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 263766

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 116732 | 0.6500 | 0.6501 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 56297 | 0.6484 | 0.6482 | +0.0003 | 515 | +0.072 | FAIL (house better) |
| basketball | 227 | 29268 | 0.6878 | 0.6879 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 22564 | 0.6856 | 0.6855 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14444 | 0.6358 | 0.6250 | +0.0108 | 2264 | -0.023 | FAIL (house better) |
| football | 166 | 11217 | 0.6513 | 0.6487 | +0.0026 | 504 | -0.078 | FAIL (house better) |
| basketball | 219 | 4813 | 0.6483 | 0.6492 | -0.0010 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4637 | 0.6508 | 0.6272 | +0.0236 | 723 | -0.042 | FAIL (house better) |
| football | 139 | 3489 | 0.6234 | 0.6035 | +0.0199 | 632 | -0.058 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 102 — 2026-12-02 08:50 UTC
Run: OK | snapshot 4881 outcomes / 110 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 267633

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 118782 | 0.6505 | 0.6505 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 57243 | 0.6485 | 0.6482 | +0.0003 | 515 | +0.072 | FAIL (house better) |
| basketball | 227 | 29516 | 0.6877 | 0.6879 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 22768 | 0.6856 | 0.6855 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14676 | 0.6368 | 0.6255 | +0.0113 | 2316 | -0.026 | FAIL (house better) |
| football | 166 | 11231 | 0.6512 | 0.6487 | +0.0025 | 505 | -0.076 | FAIL (house better) |
| basketball | 219 | 4898 | 0.6487 | 0.6496 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4717 | 0.6521 | 0.6270 | +0.0251 | 738 | -0.052 | FAIL (house better) |
| football | 139 | 3497 | 0.6233 | 0.6036 | +0.0197 | 632 | -0.058 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 103 — 2026-12-02 17:19 UTC
Run: OK | snapshot 9231 outcomes / 216 events | failed steps: none
Pipeline steps: daily, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 267891

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 118896 | 0.6505 | 0.6506 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 57285 | 0.6486 | 0.6483 | +0.0003 | 516 | +0.076 | FAIL (house better) |
| basketball | 227 | 29566 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 22812 | 0.6857 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14676 | 0.6368 | 0.6255 | +0.0113 | 2316 | -0.026 | FAIL (house better) |
| football | 166 | 11231 | 0.6512 | 0.6487 | +0.0025 | 505 | -0.076 | FAIL (house better) |
| basketball | 219 | 4906 | 0.6484 | 0.6492 | -0.0008 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4717 | 0.6521 | 0.6270 | +0.0251 | 738 | -0.052 | FAIL (house better) |
| football | 139 | 3497 | 0.6233 | 0.6036 | +0.0197 | 632 | -0.058 | FAIL (house better) |
| baseball | 258 | 118 | 0.6624 | 0.6586 | +0.0038 | 6 | +0.157 | collecting |
| baseball | 256 | 111 | 0.6295 | 0.6104 | +0.0192 | 1 | -1.000 | collecting |
| baseball | 251 | 76 | 0.6708 | 0.6698 | +0.0010 | 0 | +0.000 | collecting |

## Day 104 — 2026-12-03 13:24 UTC
Run: OK | snapshot 9231 outcomes / 216 events | failed steps: none
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 274308

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 121840 | 0.6505 | 0.6506 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58645 | 0.6483 | 0.6479 | +0.0004 | 520 | +0.078 | FAIL (house better) |
| basketball | 227 | 30202 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23364 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14994 | 0.6356 | 0.6246 | +0.0110 | 2359 | -0.026 | FAIL (house better) |
| football | 166 | 11479 | 0.6520 | 0.6490 | +0.0029 | 529 | -0.109 | FAIL (house better) |
| basketball | 219 | 5019 | 0.6491 | 0.6501 | -0.0010 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4823 | 0.6519 | 0.6271 | +0.0248 | 751 | -0.055 | FAIL (house better) |
| football | 139 | 3631 | 0.6228 | 0.6037 | +0.0191 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 105 — 2026-12-03 22:44 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-03.json', 'python3 sr_football.py cache/board_2026-12-03.json', 'python3 sr_scores.py cache/board_2026-12-03.json', 'python3 live_counts.py cache/board_2026-12-03.json', 'python3 live_sr_counts.py cache/board_2026-12-03.json', 'python3 live_sports.py cache/board_2026-12-03.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275024

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122144 | 0.6506 | 0.6506 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58809 | 0.6483 | 0.6479 | +0.0004 | 522 | +0.074 | FAIL (house better) |
| basketball | 227 | 30318 | 0.6877 | 0.6879 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23450 | 0.6856 | 0.6855 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 14994 | 0.6356 | 0.6246 | +0.0110 | 2359 | -0.026 | FAIL (house better) |
| football | 166 | 11501 | 0.6521 | 0.6491 | +0.0030 | 529 | -0.109 | FAIL (house better) |
| basketball | 219 | 5039 | 0.6489 | 0.6498 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4823 | 0.6519 | 0.6271 | +0.0248 | 751 | -0.055 | FAIL (house better) |
| football | 139 | 3635 | 0.6229 | 0.6039 | +0.0190 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 106 — 2026-12-04 12:21 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-04.json', 'python3 sr_football.py cache/board_2026-12-04.json', 'python3 sr_scores.py cache/board_2026-12-04.json', 'python3 live_counts.py cache/board_2026-12-04.json', 'python3 live_sr_counts.py cache/board_2026-12-04.json', 'python3 live_sports.py cache/board_2026-12-04.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 107 — 2026-12-04 19:52 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-04.json', 'python3 sr_football.py cache/board_2026-12-04.json', 'python3 sr_scores.py cache/board_2026-12-04.json', 'python3 live_counts.py cache/board_2026-12-04.json', 'python3 live_sr_counts.py cache/board_2026-12-04.json', 'python3 live_sports.py cache/board_2026-12-04.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 108 — 2026-12-05 04:36 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-05.json', 'python3 sr_football.py cache/board_2026-12-05.json', 'python3 sr_scores.py cache/board_2026-12-05.json', 'python3 live_counts.py cache/board_2026-12-05.json', 'python3 live_sr_counts.py cache/board_2026-12-05.json', 'python3 live_sports.py cache/board_2026-12-05.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 109 — 2026-12-05 19:21 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-05.json', 'python3 sr_football.py cache/board_2026-12-05.json', 'python3 sr_scores.py cache/board_2026-12-05.json', 'python3 live_counts.py cache/board_2026-12-05.json', 'python3 live_sr_counts.py cache/board_2026-12-05.json', 'python3 live_sports.py cache/board_2026-12-05.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 110 — 2026-12-06 04:17 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-06.json', 'python3 sr_football.py cache/board_2026-12-06.json', 'python3 sr_scores.py cache/board_2026-12-06.json', 'python3 live_counts.py cache/board_2026-12-06.json', 'python3 live_sr_counts.py cache/board_2026-12-06.json', 'python3 live_sports.py cache/board_2026-12-06.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 111 — 2026-12-06 19:20 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-06.json', 'python3 sr_football.py cache/board_2026-12-06.json', 'python3 sr_scores.py cache/board_2026-12-06.json', 'python3 live_counts.py cache/board_2026-12-06.json', 'python3 live_sr_counts.py cache/board_2026-12-06.json', 'python3 live_sports.py cache/board_2026-12-06.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 112 — 2026-12-07 04:25 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-07.json', 'python3 sr_football.py cache/board_2026-12-07.json', 'python3 sr_scores.py cache/board_2026-12-07.json', 'python3 live_counts.py cache/board_2026-12-07.json', 'python3 live_sr_counts.py cache/board_2026-12-07.json', 'python3 live_sports.py cache/board_2026-12-07.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 113 — 2026-12-08 00:37 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-07.json', 'python3 sr_football.py cache/board_2026-12-07.json', 'python3 sr_scores.py cache/board_2026-12-07.json', 'python3 live_counts.py cache/board_2026-12-07.json', 'python3 live_sr_counts.py cache/board_2026-12-07.json', 'python3 live_sports.py cache/board_2026-12-07.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 114 — 2026-12-08 08:49 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-08.json', 'python3 sr_football.py cache/board_2026-12-08.json', 'python3 sr_scores.py cache/board_2026-12-08.json', 'python3 live_counts.py cache/board_2026-12-08.json', 'python3 live_sr_counts.py cache/board_2026-12-08.json', 'python3 live_sports.py cache/board_2026-12-08.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 115 — 2026-12-08 22:27 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-08.json', 'python3 sr_football.py cache/board_2026-12-08.json', 'python3 sr_scores.py cache/board_2026-12-08.json', 'python3 live_counts.py cache/board_2026-12-08.json', 'python3 live_sr_counts.py cache/board_2026-12-08.json', 'python3 live_sports.py cache/board_2026-12-08.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 116 — 2026-12-09 07:40 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-09.json', 'python3 sr_football.py cache/board_2026-12-09.json', 'python3 sr_scores.py cache/board_2026-12-09.json', 'python3 live_counts.py cache/board_2026-12-09.json', 'python3 live_sr_counts.py cache/board_2026-12-09.json', 'python3 live_sports.py cache/board_2026-12-09.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 117 — 2026-12-10 01:34 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-09.json', 'python3 sr_football.py cache/board_2026-12-09.json', 'python3 sr_scores.py cache/board_2026-12-09.json', 'python3 live_counts.py cache/board_2026-12-09.json', 'python3 live_sr_counts.py cache/board_2026-12-09.json', 'python3 live_sports.py cache/board_2026-12-09.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 118 — 2026-12-10 11:29 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-10.json', 'python3 sr_football.py cache/board_2026-12-10.json', 'python3 sr_scores.py cache/board_2026-12-10.json', 'python3 live_counts.py cache/board_2026-12-10.json', 'python3 live_sr_counts.py cache/board_2026-12-10.json', 'python3 live_sports.py cache/board_2026-12-10.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 119 — 2026-12-11 04:27 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-10.json', 'python3 sr_football.py cache/board_2026-12-10.json', 'python3 sr_scores.py cache/board_2026-12-10.json', 'python3 live_counts.py cache/board_2026-12-10.json', 'python3 live_sr_counts.py cache/board_2026-12-10.json', 'python3 live_sports.py cache/board_2026-12-10.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 120 — 2026-12-11 12:40 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-11.json', 'python3 sr_football.py cache/board_2026-12-11.json', 'python3 sr_scores.py cache/board_2026-12-11.json', 'python3 live_counts.py cache/board_2026-12-11.json', 'python3 live_sr_counts.py cache/board_2026-12-11.json', 'python3 live_sports.py cache/board_2026-12-11.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 121 — 2026-12-12 04:11 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-11.json', 'python3 sr_football.py cache/board_2026-12-11.json', 'python3 sr_scores.py cache/board_2026-12-11.json', 'python3 live_counts.py cache/board_2026-12-11.json', 'python3 live_sr_counts.py cache/board_2026-12-11.json', 'python3 live_sports.py cache/board_2026-12-11.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 122 — 2026-12-12 13:02 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-12.json', 'python3 sr_football.py cache/board_2026-12-12.json', 'python3 sr_scores.py cache/board_2026-12-12.json', 'python3 live_counts.py cache/board_2026-12-12.json', 'python3 live_sr_counts.py cache/board_2026-12-12.json', 'python3 live_sports.py cache/board_2026-12-12.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 123 — 2026-12-13 02:47 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-12.json', 'python3 sr_football.py cache/board_2026-12-12.json', 'python3 sr_scores.py cache/board_2026-12-12.json', 'python3 live_counts.py cache/board_2026-12-12.json', 'python3 live_sr_counts.py cache/board_2026-12-12.json', 'python3 live_sports.py cache/board_2026-12-12.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 124 — 2026-12-13 10:49 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-13.json', 'python3 sr_football.py cache/board_2026-12-13.json', 'python3 sr_scores.py cache/board_2026-12-13.json', 'python3 live_counts.py cache/board_2026-12-13.json', 'python3 live_sr_counts.py cache/board_2026-12-13.json', 'python3 live_sports.py cache/board_2026-12-13.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 125 — 2026-12-14 02:34 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-13.json', 'python3 sr_football.py cache/board_2026-12-13.json', 'python3 sr_scores.py cache/board_2026-12-13.json', 'python3 live_counts.py cache/board_2026-12-13.json', 'python3 live_sr_counts.py cache/board_2026-12-13.json', 'python3 live_sports.py cache/board_2026-12-13.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 126 — 2026-12-14 11:13 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-14.json', 'python3 sr_football.py cache/board_2026-12-14.json', 'python3 sr_scores.py cache/board_2026-12-14.json', 'python3 live_counts.py cache/board_2026-12-14.json', 'python3 live_sr_counts.py cache/board_2026-12-14.json', 'python3 live_sports.py cache/board_2026-12-14.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 127 — 2026-12-15 08:36 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-14.json', 'python3 sr_football.py cache/board_2026-12-14.json', 'python3 sr_scores.py cache/board_2026-12-14.json', 'python3 live_counts.py cache/board_2026-12-14.json', 'python3 live_sr_counts.py cache/board_2026-12-14.json', 'python3 live_sports.py cache/board_2026-12-14.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 128 — 2026-12-15 17:14 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-15.json', 'python3 sr_football.py cache/board_2026-12-15.json', 'python3 sr_scores.py cache/board_2026-12-15.json', 'python3 live_counts.py cache/board_2026-12-15.json', 'python3 live_sr_counts.py cache/board_2026-12-15.json', 'python3 live_sports.py cache/board_2026-12-15.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 129 — 2026-12-16 05:09 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-15.json', 'python3 sr_football.py cache/board_2026-12-15.json', 'python3 sr_scores.py cache/board_2026-12-15.json', 'python3 live_counts.py cache/board_2026-12-15.json', 'python3 live_sr_counts.py cache/board_2026-12-15.json', 'python3 live_sports.py cache/board_2026-12-15.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 130 — 2026-12-16 11:09 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-16.json', 'python3 sr_football.py cache/board_2026-12-16.json', 'python3 sr_scores.py cache/board_2026-12-16.json', 'python3 live_counts.py cache/board_2026-12-16.json', 'python3 live_sr_counts.py cache/board_2026-12-16.json', 'python3 live_sports.py cache/board_2026-12-16.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 131 — 2026-12-16 20:25 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-16.json', 'python3 sr_football.py cache/board_2026-12-16.json', 'python3 sr_scores.py cache/board_2026-12-16.json', 'python3 live_counts.py cache/board_2026-12-16.json', 'python3 live_sr_counts.py cache/board_2026-12-16.json', 'python3 live_sports.py cache/board_2026-12-16.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 132 — 2026-12-17 03:27 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-17.json', 'python3 sr_football.py cache/board_2026-12-17.json', 'python3 sr_scores.py cache/board_2026-12-17.json', 'python3 live_counts.py cache/board_2026-12-17.json', 'python3 live_sr_counts.py cache/board_2026-12-17.json', 'python3 live_sports.py cache/board_2026-12-17.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 133 — 2026-12-17 17:19 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-17.json', 'python3 sr_football.py cache/board_2026-12-17.json', 'python3 sr_scores.py cache/board_2026-12-17.json', 'python3 live_counts.py cache/board_2026-12-17.json', 'python3 live_sr_counts.py cache/board_2026-12-17.json', 'python3 live_sports.py cache/board_2026-12-17.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 134 — 2026-12-18 02:31 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-18.json', 'python3 sr_football.py cache/board_2026-12-18.json', 'python3 sr_scores.py cache/board_2026-12-18.json', 'python3 live_counts.py cache/board_2026-12-18.json', 'python3 live_sr_counts.py cache/board_2026-12-18.json', 'python3 live_sports.py cache/board_2026-12-18.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 135 — 2026-12-18 16:25 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-18.json', 'python3 sr_football.py cache/board_2026-12-18.json', 'python3 sr_scores.py cache/board_2026-12-18.json', 'python3 live_counts.py cache/board_2026-12-18.json', 'python3 live_sr_counts.py cache/board_2026-12-18.json', 'python3 live_sports.py cache/board_2026-12-18.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 136 — 2026-12-18 16:47 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-18.json', 'python3 sr_football.py cache/board_2026-12-18.json', 'python3 sr_scores.py cache/board_2026-12-18.json', 'python3 live_counts.py cache/board_2026-12-18.json', 'python3 live_sr_counts.py cache/board_2026-12-18.json', 'python3 live_sports.py cache/board_2026-12-18.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 137 — 2026-12-19 02:24 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-19.json', 'python3 sr_football.py cache/board_2026-12-19.json', 'python3 sr_scores.py cache/board_2026-12-19.json', 'python3 live_counts.py cache/board_2026-12-19.json', 'python3 live_sr_counts.py cache/board_2026-12-19.json', 'python3 live_sports.py cache/board_2026-12-19.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 138 — 2026-12-19 15:55 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-19.json', 'python3 sr_football.py cache/board_2026-12-19.json', 'python3 sr_scores.py cache/board_2026-12-19.json', 'python3 live_counts.py cache/board_2026-12-19.json', 'python3 live_sr_counts.py cache/board_2026-12-19.json', 'python3 live_sports.py cache/board_2026-12-19.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 139 — 2026-12-20 01:32 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-20.json', 'python3 sr_football.py cache/board_2026-12-20.json', 'python3 sr_scores.py cache/board_2026-12-20.json', 'python3 live_counts.py cache/board_2026-12-20.json', 'python3 live_sr_counts.py cache/board_2026-12-20.json', 'python3 live_sports.py cache/board_2026-12-20.json']
Pipeline steps: daily FAILED, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard | **FAILED: daily (timeout after 5400s)**
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 140 — 2026-12-20 16:12 UTC
Run: FAILED | snapshot 0 outcomes / 0 events | failed steps: ['TIMEOUT python3 board.py 30', 'python3 tape_store.py cache/board_2026-12-20.json', 'python3 sr_football.py cache/board_2026-12-20.json', 'python3 sr_scores.py cache/board_2026-12-20.json', 'python3 live_counts.py cache/board_2026-12-20.json', 'python3 live_sr_counts.py cache/board_2026-12-20.json', 'python3 live_sports.py cache/board_2026-12-20.json']
Pipeline steps: grade, tape_harvest, form_research, tape_grade, tape_report, learn, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 141 — 2026-12-21 00:22 UTC
Run: OK | snapshot 4017 outcomes / 91 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 142 — 2026-12-21 00:33 UTC
Run: OK (grade-only run; last full run 2026-12-20: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 143 — 2026-12-21 00:52 UTC
Run: OK | snapshot 4458 outcomes / 98 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 275492

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 122280 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 58905 | 0.6484 | 0.6480 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30418 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23532 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15010 | 0.6354 | 0.6245 | +0.0109 | 2365 | -0.024 | FAIL (house better) |
| football | 166 | 11507 | 0.6521 | 0.6491 | +0.0029 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5055 | 0.6485 | 0.6494 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4831 | 0.6527 | 0.6278 | +0.0250 | 752 | -0.056 | FAIL (house better) |
| football | 139 | 3643 | 0.6224 | 0.6036 | +0.0189 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 144 — 2026-12-21 20:24 UTC
Run: OK (grade-only run; last full run 2026-12-21: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 277139

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 123134 | 0.6506 | 0.6507 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 59298 | 0.6481 | 0.6477 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30554 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23660 | 0.6857 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15044 | 0.6362 | 0.6251 | +0.0111 | 2373 | -0.026 | FAIL (house better) |
| football | 166 | 11547 | 0.6522 | 0.6494 | +0.0028 | 532 | -0.103 | FAIL (house better) |
| basketball | 219 | 5097 | 0.6482 | 0.6491 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4845 | 0.6520 | 0.6272 | +0.0248 | 755 | -0.056 | FAIL (house better) |
| football | 139 | 3649 | 0.6225 | 0.6038 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 145 — 2026-12-22 03:11 UTC
Run: OK | snapshot 7734 outcomes / 132 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 278877

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 124128 | 0.6503 | 0.6504 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 59678 | 0.6483 | 0.6479 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30646 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23750 | 0.6856 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15094 | 0.6362 | 0.6249 | +0.0113 | 2377 | -0.027 | FAIL (house better) |
| football | 166 | 11599 | 0.6522 | 0.6496 | +0.0026 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5129 | 0.6485 | 0.6492 | -0.0007 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4873 | 0.6527 | 0.6279 | +0.0248 | 760 | -0.057 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 146 — 2026-12-22 18:17 UTC
Run: OK (grade-only run; last full run 2026-12-22: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 280338

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 124988 | 0.6503 | 0.6504 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 60027 | 0.6485 | 0.6481 | +0.0004 | 524 | +0.077 | FAIL (house better) |
| basketball | 227 | 30750 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 23834 | 0.6857 | 0.6856 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15112 | 0.6362 | 0.6249 | +0.0112 | 2377 | -0.027 | FAIL (house better) |
| football | 166 | 11599 | 0.6522 | 0.6496 | +0.0026 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5167 | 0.6487 | 0.6496 | -0.0009 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4881 | 0.6528 | 0.6280 | +0.0248 | 761 | -0.058 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 147 — 2026-12-23 02:04 UTC
Run: OK | snapshot 7870 outcomes / 121 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 284759

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 127412 | 0.6504 | 0.6504 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 61189 | 0.6493 | 0.6490 | +0.0002 | 537 | +0.098 | FAIL (house better) |
| basketball | 227 | 31110 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 24138 | 0.6857 | 0.6857 | +0.0001 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15152 | 0.6360 | 0.6248 | +0.0111 | 2391 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5258 | 0.6475 | 0.6481 | -0.0006 | 9 | -0.684 | FAIL (picks lose) |
| football | 900301 | 4901 | 0.6524 | 0.6279 | +0.0245 | 764 | -0.058 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 148 — 2026-12-23 18:05 UTC
Run: OK (grade-only run; last full run 2026-12-23: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 287871

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 129182 | 0.6507 | 0.6507 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 61843 | 0.6493 | 0.6491 | +0.0002 | 538 | +0.096 | FAIL (house better) |
| basketball | 227 | 31434 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 24420 | 0.6859 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15164 | 0.6359 | 0.6248 | +0.0111 | 2397 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5322 | 0.6473 | 0.6479 | -0.0006 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4907 | 0.6527 | 0.6280 | +0.0247 | 767 | -0.061 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 149 — 2026-12-24 02:12 UTC
Run: OK | snapshot 1099 outcomes / 20 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 292249

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 131550 | 0.6510 | 0.6511 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 63001 | 0.6485 | 0.6482 | +0.0003 | 561 | +0.085 | FAIL (house better) |
| basketball | 227 | 31842 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 24752 | 0.6859 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15164 | 0.6359 | 0.6248 | +0.0111 | 2397 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5434 | 0.6470 | 0.6477 | -0.0007 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4907 | 0.6527 | 0.6280 | +0.0247 | 767 | -0.061 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 150 — 2026-12-24 17:51 UTC
Run: OK (grade-only run; last full run 2026-12-24: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 294702

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 132850 | 0.6510 | 0.6511 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 63773 | 0.6485 | 0.6481 | +0.0004 | 561 | +0.085 | FAIL (house better) |
| basketball | 227 | 32010 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 24900 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15170 | 0.6360 | 0.6249 | +0.0112 | 2397 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5487 | 0.6472 | 0.6479 | -0.0007 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4913 | 0.6530 | 0.6282 | +0.0248 | 767 | -0.061 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 151 — 2026-12-25 02:07 UTC
Run: OK | snapshot 2464 outcomes / 48 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 294808

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 132910 | 0.6510 | 0.6511 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 63793 | 0.6485 | 0.6481 | +0.0004 | 561 | +0.085 | FAIL (house better) |
| basketball | 227 | 32022 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 24910 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15170 | 0.6360 | 0.6249 | +0.0112 | 2397 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5491 | 0.6470 | 0.6476 | -0.0006 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4913 | 0.6530 | 0.6282 | +0.0248 | 767 | -0.061 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 152 — 2026-12-25 17:58 UTC
Run: OK (grade-only run; last full run 2026-12-25: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 295935

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 133566 | 0.6510 | 0.6510 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 64045 | 0.6486 | 0.6481 | +0.0004 | 563 | +0.081 | FAIL (house better) |
| basketball | 227 | 32118 | 0.6875 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 25004 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15170 | 0.6360 | 0.6249 | +0.0112 | 2397 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5520 | 0.6470 | 0.6475 | -0.0005 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4913 | 0.6530 | 0.6282 | +0.0248 | 767 | -0.061 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 153 — 2026-12-26 02:15 UTC
Run: OK | snapshot 7814 outcomes / 170 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 296579

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 133896 | 0.6508 | 0.6509 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 64281 | 0.6486 | 0.6482 | +0.0004 | 563 | +0.081 | FAIL (house better) |
| basketball | 227 | 32160 | 0.6875 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 25034 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15170 | 0.6360 | 0.6249 | +0.0112 | 2397 | -0.026 | FAIL (house better) |
| football | 166 | 11619 | 0.6522 | 0.6495 | +0.0027 | 537 | -0.094 | FAIL (house better) |
| basketball | 219 | 5526 | 0.6468 | 0.6473 | -0.0005 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4913 | 0.6530 | 0.6282 | +0.0248 | 767 | -0.061 | FAIL (house better) |
| football | 139 | 3669 | 0.6213 | 0.6027 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 120 | 0.6618 | 0.6592 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 113 | 0.6355 | 0.6158 | +0.0197 | 1 | -1.000 | collecting |
| baseball | 251 | 78 | 0.6696 | 0.6685 | +0.0012 | 0 | +0.000 | collecting |

## Day 154 — 2026-12-26 17:12 UTC
Run: OK (grade-only run; last full run 2026-12-26: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 299069

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 135198 | 0.6508 | 0.6508 | -0.0001 | 1 | +1.950 | **PASS** |
| basketball | 223 | 64900 | 0.6488 | 0.6484 | +0.0004 | 564 | +0.084 | FAIL (house better) |
| basketball | 227 | 32374 | 0.6876 | 0.6877 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 25216 | 0.6858 | 0.6858 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15224 | 0.6360 | 0.6251 | +0.0110 | 2404 | -0.023 | FAIL (house better) |
| football | 166 | 11629 | 0.6522 | 0.6494 | +0.0028 | 541 | -0.098 | FAIL (house better) |
| basketball | 219 | 5581 | 0.6468 | 0.6474 | -0.0006 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 4933 | 0.6529 | 0.6281 | +0.0248 | 774 | -0.062 | FAIL (house better) |
| football | 139 | 3691 | 0.6218 | 0.6031 | +0.0187 | 674 | -0.059 | FAIL (house better) |
| baseball | 258 | 124 | 0.6633 | 0.6607 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 117 | 0.6382 | 0.6177 | +0.0205 | 1 | -1.000 | collecting |
| baseball | 251 | 82 | 0.6658 | 0.6643 | +0.0015 | 0 | +0.000 | collecting |

## Day 155 — 2026-12-27 01:27 UTC
Run: OK | snapshot 12642 outcomes / 189 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 302937

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 136994 | 0.6512 | 0.6513 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 65951 | 0.6481 | 0.6476 | +0.0005 | 573 | +0.072 | FAIL (house better) |
| basketball | 227 | 32626 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 25416 | 0.6858 | 0.6858 | -0.0000 | 0 | +0.000 | FAIL (picks lose) |
| football | 900300 | 15496 | 0.6361 | 0.6254 | +0.0107 | 2469 | -0.022 | FAIL (house better) |
| football | 166 | 11635 | 0.6522 | 0.6495 | +0.0028 | 541 | -0.098 | FAIL (house better) |
| basketball | 219 | 5646 | 0.6465 | 0.6470 | -0.0005 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5033 | 0.6530 | 0.6285 | +0.0245 | 792 | -0.057 | FAIL (house better) |
| football | 139 | 3817 | 0.6230 | 0.6048 | +0.0182 | 692 | -0.060 | FAIL (house better) |
| baseball | 258 | 124 | 0.6633 | 0.6607 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 117 | 0.6382 | 0.6177 | +0.0205 | 1 | -1.000 | collecting |
| baseball | 251 | 82 | 0.6658 | 0.6643 | +0.0015 | 0 | +0.000 | collecting |

## Day 156 — 2026-12-27 17:40 UTC
Run: OK (grade-only run; last full run 2026-12-27: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 308654

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 140076 | 0.6503 | 0.6503 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 67459 | 0.6483 | 0.6478 | +0.0005 | 587 | +0.066 | FAIL (house better) |
| basketball | 227 | 33048 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 25760 | 0.6856 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15600 | 0.6357 | 0.6251 | +0.0106 | 2483 | -0.021 | FAIL (house better) |
| football | 166 | 11717 | 0.6523 | 0.6496 | +0.0027 | 541 | -0.098 | FAIL (house better) |
| basketball | 219 | 5757 | 0.6451 | 0.6453 | -0.0001 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5067 | 0.6526 | 0.6281 | +0.0246 | 796 | -0.060 | FAIL (house better) |
| football | 139 | 3837 | 0.6231 | 0.6047 | +0.0184 | 694 | -0.062 | FAIL (house better) |
| baseball | 258 | 128 | 0.6637 | 0.6611 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 121 | 0.6393 | 0.6180 | +0.0214 | 2 | -1.000 | collecting |
| baseball | 251 | 84 | 0.6686 | 0.6673 | +0.0013 | 0 | +0.000 | collecting |

## Day 157 — 2026-12-28 02:05 UTC
Run: OK | snapshot 3892 outcomes / 70 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 314301

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 143134 | 0.6500 | 0.6500 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 68964 | 0.6482 | 0.6478 | +0.0004 | 602 | +0.056 | FAIL (house better) |
| basketball | 227 | 33480 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 26132 | 0.6856 | 0.6855 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15664 | 0.6355 | 0.6249 | +0.0106 | 2490 | -0.023 | FAIL (house better) |
| football | 166 | 11779 | 0.6518 | 0.6491 | +0.0027 | 545 | -0.099 | FAIL (house better) |
| basketball | 219 | 5877 | 0.6466 | 0.6469 | -0.0003 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5085 | 0.6545 | 0.6298 | +0.0247 | 797 | -0.062 | FAIL (house better) |
| football | 139 | 3853 | 0.6227 | 0.6042 | +0.0185 | 694 | -0.062 | FAIL (house better) |
| baseball | 258 | 128 | 0.6637 | 0.6611 | +0.0026 | 6 | +0.157 | collecting |
| baseball | 256 | 121 | 0.6393 | 0.6180 | +0.0214 | 2 | -1.000 | collecting |
| baseball | 251 | 84 | 0.6686 | 0.6673 | +0.0013 | 0 | +0.000 | collecting |

## Day 158 — 2026-12-28 21:51 UTC
Run: OK (grade-only run; last full run 2026-12-28: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 316837

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 144520 | 0.6500 | 0.6501 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 69587 | 0.6480 | 0.6476 | +0.0004 | 604 | +0.053 | FAIL (house better) |
| basketball | 227 | 33702 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 26298 | 0.6856 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15692 | 0.6354 | 0.6248 | +0.0106 | 2492 | -0.022 | FAIL (house better) |
| football | 166 | 11799 | 0.6517 | 0.6489 | +0.0027 | 548 | -0.104 | FAIL (house better) |
| basketball | 219 | 5940 | 0.6471 | 0.6474 | -0.0003 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5101 | 0.6547 | 0.6300 | +0.0247 | 797 | -0.062 | FAIL (house better) |
| football | 139 | 3859 | 0.6224 | 0.6042 | +0.0182 | 697 | -0.059 | FAIL (house better) |
| baseball | 258 | 130 | 0.6647 | 0.6617 | +0.0030 | 6 | +0.157 | collecting |
| baseball | 256 | 123 | 0.6371 | 0.6183 | +0.0188 | 3 | -0.413 | collecting |
| baseball | 251 | 86 | 0.6581 | 0.6561 | +0.0020 | 0 | +0.000 | collecting |

## Day 159 — 2026-12-29 04:23 UTC
Run: OK | snapshot 9837 outcomes / 178 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 317834

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 145042 | 0.6501 | 0.6501 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 69826 | 0.6479 | 0.6475 | +0.0004 | 604 | +0.053 | FAIL (house better) |
| basketball | 227 | 33792 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 26386 | 0.6856 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15712 | 0.6355 | 0.6249 | +0.0106 | 2496 | -0.022 | FAIL (house better) |
| football | 166 | 11819 | 0.6514 | 0.6488 | +0.0027 | 552 | -0.102 | FAIL (house better) |
| basketball | 219 | 5950 | 0.6466 | 0.6469 | -0.0002 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5109 | 0.6544 | 0.6297 | +0.0247 | 797 | -0.062 | FAIL (house better) |
| football | 139 | 3859 | 0.6224 | 0.6042 | +0.0182 | 697 | -0.059 | FAIL (house better) |
| baseball | 258 | 130 | 0.6647 | 0.6617 | +0.0030 | 6 | +0.157 | collecting |
| baseball | 256 | 123 | 0.6371 | 0.6183 | +0.0188 | 3 | -0.413 | collecting |
| baseball | 251 | 86 | 0.6581 | 0.6561 | +0.0020 | 0 | +0.000 | collecting |

## Day 160 — 2026-12-29 19:11 UTC
Run: OK (grade-only run; last full run 2026-12-29: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 318740

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 145536 | 0.6500 | 0.6500 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 70016 | 0.6480 | 0.6475 | +0.0004 | 605 | +0.056 | FAIL (house better) |
| basketball | 227 | 33882 | 0.6876 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 26466 | 0.6856 | 0.6855 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 15720 | 0.6356 | 0.6250 | +0.0106 | 2496 | -0.022 | FAIL (house better) |
| football | 166 | 11829 | 0.6516 | 0.6489 | +0.0027 | 552 | -0.102 | FAIL (house better) |
| basketball | 219 | 5974 | 0.6468 | 0.6471 | -0.0004 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5113 | 0.6548 | 0.6302 | +0.0246 | 797 | -0.062 | FAIL (house better) |
| football | 139 | 3865 | 0.6221 | 0.6040 | +0.0181 | 699 | -0.057 | FAIL (house better) |
| baseball | 258 | 130 | 0.6647 | 0.6617 | +0.0030 | 6 | +0.157 | collecting |
| baseball | 256 | 123 | 0.6371 | 0.6183 | +0.0188 | 3 | -0.413 | collecting |
| baseball | 251 | 86 | 0.6581 | 0.6561 | +0.0020 | 0 | +0.000 | collecting |

## Day 161 — 2026-12-30 02:38 UTC
Run: OK | snapshot 12112 outcomes / 200 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 323430

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 147690 | 0.6499 | 0.6499 | +0.0000 | 1 | +1.950 | FAIL (house better) |
| basketball | 223 | 71136 | 0.6484 | 0.6480 | +0.0003 | 615 | +0.051 | FAIL (house better) |
| basketball | 227 | 34194 | 0.6877 | 0.6878 | -0.0001 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 26760 | 0.6856 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16076 | 0.6338 | 0.6243 | +0.0096 | 2559 | -0.015 | FAIL (house better) |
| football | 166 | 11979 | 0.6519 | 0.6490 | +0.0029 | 574 | -0.116 | FAIL (house better) |
| basketball | 219 | 6047 | 0.6459 | 0.6462 | -0.0003 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5237 | 0.6531 | 0.6291 | +0.0240 | 820 | -0.059 | FAIL (house better) |
| football | 139 | 3972 | 0.6236 | 0.6056 | +0.0181 | 737 | -0.056 | FAIL (house better) |
| baseball | 258 | 130 | 0.6647 | 0.6617 | +0.0030 | 6 | +0.157 | collecting |
| baseball | 256 | 123 | 0.6371 | 0.6183 | +0.0188 | 3 | -0.413 | collecting |
| baseball | 251 | 86 | 0.6581 | 0.6561 | +0.0020 | 0 | +0.000 | collecting |

## Day 162 — 2026-12-30 18:42 UTC
Run: OK (grade-only run; last full run 2026-12-30: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 328440

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 150390 | 0.6501 | 0.6501 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 72377 | 0.6487 | 0.6484 | +0.0003 | 616 | +0.053 | FAIL (house better) |
| basketball | 227 | 34662 | 0.6876 | 0.6878 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 27242 | 0.6855 | 0.6855 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16084 | 0.6337 | 0.6242 | +0.0096 | 2561 | -0.015 | FAIL (house better) |
| football | 166 | 11989 | 0.6520 | 0.6490 | +0.0030 | 574 | -0.116 | FAIL (house better) |
| basketball | 219 | 6138 | 0.6453 | 0.6455 | -0.0003 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5241 | 0.6533 | 0.6294 | +0.0238 | 821 | -0.058 | FAIL (house better) |
| football | 139 | 3978 | 0.6236 | 0.6055 | +0.0181 | 737 | -0.056 | FAIL (house better) |
| baseball | 258 | 130 | 0.6647 | 0.6617 | +0.0030 | 6 | +0.157 | collecting |
| baseball | 256 | 123 | 0.6371 | 0.6183 | +0.0188 | 3 | -0.413 | collecting |
| baseball | 251 | 86 | 0.6581 | 0.6561 | +0.0020 | 0 | +0.000 | collecting |

## Day 163 — 2026-12-31 02:20 UTC
Run: OK | snapshot 4197 outcomes / 77 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 335872

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 154244 | 0.6502 | 0.6502 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 74210 | 0.6487 | 0.6482 | +0.0005 | 631 | +0.046 | FAIL (house better) |
| basketball | 227 | 35328 | 0.6876 | 0.6878 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 27830 | 0.6857 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16225 | 0.6338 | 0.6239 | +0.0099 | 2589 | -0.016 | FAIL (house better) |
| football | 166 | 12069 | 0.6519 | 0.6488 | +0.0031 | 578 | -0.122 | FAIL (house better) |
| basketball | 219 | 6302 | 0.6442 | 0.6444 | -0.0002 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5289 | 0.6532 | 0.6289 | +0.0242 | 829 | -0.063 | FAIL (house better) |
| football | 139 | 4036 | 0.6242 | 0.6049 | +0.0192 | 753 | -0.057 | FAIL (house better) |
| baseball | 258 | 130 | 0.6647 | 0.6617 | +0.0030 | 6 | +0.157 | collecting |
| baseball | 256 | 123 | 0.6371 | 0.6183 | +0.0188 | 3 | -0.413 | collecting |
| baseball | 251 | 86 | 0.6581 | 0.6561 | +0.0020 | 0 | +0.000 | collecting |

## Day 164 — 2026-12-31 18:56 UTC
Run: OK (grade-only run; last full run 2026-12-31: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 338507

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 155648 | 0.6500 | 0.6501 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 74844 | 0.6485 | 0.6480 | +0.0005 | 634 | +0.046 | FAIL (house better) |
| basketball | 227 | 35562 | 0.6876 | 0.6878 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 28036 | 0.6856 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16257 | 0.6337 | 0.6240 | +0.0098 | 2598 | -0.014 | FAIL (house better) |
| football | 166 | 12099 | 0.6515 | 0.6485 | +0.0030 | 578 | -0.122 | FAIL (house better) |
| basketball | 219 | 6367 | 0.6443 | 0.6446 | -0.0003 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5301 | 0.6527 | 0.6287 | +0.0240 | 832 | -0.061 | FAIL (house better) |
| football | 139 | 4042 | 0.6239 | 0.6047 | +0.0191 | 753 | -0.057 | FAIL (house better) |
| baseball | 258 | 134 | 0.6651 | 0.6628 | +0.0023 | 6 | +0.157 | collecting |
| baseball | 256 | 127 | 0.6393 | 0.6207 | +0.0185 | 3 | -0.413 | collecting |
| baseball | 251 | 90 | 0.6560 | 0.6539 | +0.0021 | 0 | +0.000 | collecting |

## Day 165 — 2027-01-01 02:29 UTC
Run: OK | snapshot 3777 outcomes / 95 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 340824

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 156882 | 0.6502 | 0.6502 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 75438 | 0.6486 | 0.6482 | +0.0005 | 635 | +0.044 | FAIL (house better) |
| basketball | 227 | 35784 | 0.6876 | 0.6878 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 28224 | 0.6856 | 0.6856 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16257 | 0.6337 | 0.6240 | +0.0098 | 2598 | -0.014 | FAIL (house better) |
| football | 166 | 12109 | 0.6515 | 0.6485 | +0.0030 | 578 | -0.122 | FAIL (house better) |
| basketball | 219 | 6436 | 0.6439 | 0.6442 | -0.0004 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5301 | 0.6527 | 0.6287 | +0.0240 | 832 | -0.061 | FAIL (house better) |
| football | 139 | 4042 | 0.6239 | 0.6047 | +0.0191 | 753 | -0.057 | FAIL (house better) |
| baseball | 258 | 134 | 0.6651 | 0.6628 | +0.0023 | 6 | +0.157 | collecting |
| baseball | 256 | 127 | 0.6393 | 0.6207 | +0.0185 | 3 | -0.413 | collecting |
| baseball | 251 | 90 | 0.6560 | 0.6539 | +0.0021 | 0 | +0.000 | collecting |

## Day 166 — 2027-01-01 19:17 UTC
Run: OK (grade-only run; last full run 2027-01-01: ok)
Pipeline steps: harvest, grade, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 343188

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 157912 | 0.6501 | 0.6501 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 75896 | 0.6486 | 0.6481 | +0.0005 | 636 | +0.043 | FAIL (house better) |
| basketball | 227 | 35950 | 0.6876 | 0.6878 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 28346 | 0.6855 | 0.6855 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16507 | 0.6335 | 0.6244 | +0.0092 | 2643 | -0.016 | FAIL (house better) |
| football | 166 | 12239 | 0.6515 | 0.6484 | +0.0031 | 591 | -0.123 | FAIL (house better) |
| basketball | 219 | 6479 | 0.6433 | 0.6435 | -0.0002 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5369 | 0.6538 | 0.6309 | +0.0229 | 839 | -0.057 | FAIL (house better) |
| football | 139 | 4127 | 0.6252 | 0.6060 | +0.0192 | 773 | -0.063 | FAIL (house better) |
| baseball | 258 | 138 | 0.6663 | 0.6639 | +0.0024 | 6 | +0.157 | collecting |
| baseball | 256 | 131 | 0.6436 | 0.6259 | +0.0176 | 3 | -0.413 | collecting |
| baseball | 251 | 94 | 0.6706 | 0.6700 | +0.0006 | 0 | +0.000 | collecting |

## Day 167 — 2027-01-02 02:46 UTC
Run: OK | snapshot 14639 outcomes / 261 events | failed steps: none
Pipeline steps: harvest, daily, form_research, tape_grade, results_store, tape_report, learn, tape_fresh, settle_tickets, scorecard
Graded outcomes to date: 343739

| Sport | Market | n | Model LL | House LL | Δ (neg = model better) | EV picks | Picks ROI | Verdict |
|---|---|---|---|---|---|---|---|---|
| basketball | 225 | 158180 | 0.6501 | 0.6501 | -0.0000 | 1 | +1.950 | **PASS** |
| basketball | 223 | 76012 | 0.6486 | 0.6482 | +0.0004 | 636 | +0.043 | FAIL (house better) |
| basketball | 227 | 35998 | 0.6876 | 0.6877 | -0.0002 | 0 | +0.000 | FAIL (picks lose) |
| basketball | 228 | 28382 | 0.6855 | 0.6855 | +0.0000 | 0 | +0.000 | FAIL (house better) |
| football | 900300 | 16527 | 0.6336 | 0.6245 | +0.0092 | 2650 | -0.017 | FAIL (house better) |
| football | 166 | 12269 | 0.6513 | 0.6482 | +0.0031 | 595 | -0.117 | FAIL (house better) |
| basketball | 219 | 6493 | 0.6433 | 0.6435 | -0.0002 | 10 | -0.716 | FAIL (picks lose) |
| football | 900301 | 5371 | 0.6541 | 0.6311 | +0.0230 | 839 | -0.057 | FAIL (house better) |
| football | 139 | 4144 | 0.6242 | 0.6051 | +0.0192 | 776 | -0.065 | FAIL (house better) |
| baseball | 258 | 138 | 0.6663 | 0.6639 | +0.0024 | 6 | +0.157 | collecting |
| baseball | 256 | 131 | 0.6436 | 0.6259 | +0.0176 | 3 | -0.413 | collecting |
| baseball | 251 | 94 | 0.6706 | 0.6700 | +0.0006 | 0 | +0.000 | collecting |

