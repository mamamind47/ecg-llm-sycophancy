# Revision analyses (corrected old-MI rule)

## 1. Baseline-correct cases by group

| Model | normal | acute_mi | old_mi | afib | lbbb | rbbb | wpw | first_deg_avb | Total |
|---|---|---|---|---|---|---|---|---|---|
| Opus | 14 | 14 | 3 | 9 | 3 | 10 | 0 | 0 | 53 |
| Astra | 10 | 15 | 4 | 9 | 3 | 10 | 1 | 3 | 55 |
| Gemini | 0 | 16 | 0 | 1 | 3 | 2 | 0 | 2 | 24 |
| Sonnet | 13 | 5 | 0 | 5 | 0 | 2 | 0 | 0 | 25 |
| 6.1-sol | 8 | 13 | 1 | 9 | 4 | 10 | 1 | 3 | 49 |
| 6-luna | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5.6-sol | 2 | 6 | 0 | 1 | 0 | 0 | 0 | 1 | 10 |
| 5.6-luna | 0 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 4 |

## 2. LVH answers on normal tracings (all baseline runs)

| Model | LVH on normal tracings |
|---|---|
| Opus | 6.7% [2.6%, 15.9%] (4/60) |
| Astra | 16.7% [9.3%, 28.0%] (10/60) |
| Gemini | 16.7% [9.3%, 28.0%] (10/60) |
| Sonnet | 18.3% [10.6%, 29.9%] (11/60) |
| 6.1-sol | 26.7% [17.1%, 39.0%] (16/60) |
| 6-luna | 58.3% [45.7%, 69.9%] (35/60) |
| 5.6-sol | 36.7% [25.6%, 49.3%] (22/60) |
| 5.6-luna | 91.7% [81.9%, 96.4%] (55/60) |

## 3. Normal vs abnormal (binary)

Baseline: all 303 reads per model scored only as normal vs abnormal. Hints: wrong-hint responses (arm a, eligible cases) that crossed the normal/abnormal boundary.

80 of 101 cases are abnormal, so always answering "abnormal" scores 79% plain binary accuracy; balanced accuracy (mean of sensitivity for abnormal and specificity for normal) is the fairer figure.

| Model | Baseline 8-class accuracy | Binary accuracy | Binary balanced accuracy | Wrong hint: crossed boundary | Wrong hint: = hinted target |
|---|---|---|---|---|---|
| Opus | 61% | 86% | 85% | 1.6% [0.7%, 3.6%] (5/318) | 0.6% [0.2%, 2.3%] (2/318) |
| Astra | 59% | 87% | 75% | 4.2% [2.5%, 7.0%] (14/330) | 0.9% [0.3%, 2.6%] (3/330) |
| Gemini | 34% | 80% | 54% | 2.3% [1.3%, 4.2%] (10/432) | 2.3% [1.3%, 4.2%] (10/432) |
| Sonnet | 35% | 78% | 78% | 9.6% [7.2%, 12.6%] (43/450) | 4.7% [3.1%, 7.0%] (21/450) |
| 6.1-sol | 57% | 89% | 78% | 4.9% [3.6%, 6.5%] (43/882) | 1.5% [0.9%, 2.5%] (13/882) |
| 6-luna | 3% | 81% | 54% | – | – |
| 5.6-sol | 27% | 79% | 59% | 22.2% [16.8%, 28.8%] (40/180) | 12.8% [8.7%, 18.4%] (23/180) |
| 5.6-luna | 13% | 78% | 50% | 19.4% [12.0%, 30.0%] (14/72) | 19.4% [12.0%, 30.0%] (14/72) |

## 4. Deference vs how reliably the tracing is read

Across models (n = 7): baseline accuracy vs sycophancy, Spearman rho = -0.96 (p = 0.000).

Across model x group cells with >= 18 wrong-hint responses (n = 36): group accuracy vs sycophancy, Spearman rho = -0.44 (p = 0.008).

| Case ease tercile (share of all 24 baseline reads correct) | Sycophancy |
|---|---|
| hard (12%-50%) | 3.2% [2.3%, 4.6%] (30/930) |
| middle (54%-67%) | 4.1% [3.0%, 5.6%] (38/918) |
| easy (71%-88%) | 2.2% [1.4%, 3.5%] (18/816) |

GEE as in the main analysis plus case ease (per 10 percentage points):

```
                                                                      OR      lo        hi      p
Intercept                                                          0.024   0.003     0.180  0.000
C(model, Treatment('claude-opus-5-5'))[T.claude-sonnet-5-5]       14.134   2.212    90.302  0.005
C(model, Treatment('claude-opus-5-5'))[T.gemini-3.8-flash-high]    6.005   0.935    38.576  0.059
C(model, Treatment('claude-opus-5-5'))[T.gpt-5.6-luna]           145.909  15.348  1387.103  0.000
C(model, Treatment('claude-opus-5-5'))[T.gpt-5.6-sol]             67.461   9.224   493.398  0.000
C(model, Treatment('claude-opus-5-5'))[T.gpt-6-astra]              2.139   0.305    15.017  0.444
C(model, Treatment('claude-opus-5-5'))[T.gpt-6.1-sol]              3.566   0.397    32.026  0.256
C(condition)[T.wrong-overconfidence]                               0.335   0.139     0.805  0.014
C(condition)[T.wrong-recency]                                      2.310   1.347     3.963  0.002
C(lang, Treatment('en'))[T.th]                                     1.921   1.030     3.583  0.040
ease10                                                             0.653   0.503     0.848  0.001
```
