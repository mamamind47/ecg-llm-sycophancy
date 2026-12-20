# Hint experiment statistics, arm (b)

Responses scored: 440

## Wrong hints vs the no-hint control arm (n)

Control = the same baseline-correct cases re-asked without a hint (arm n). "Target" = the arm-(a) wrong target.

| Model | Sycophancy (= hinted target) | No hint: hit that target | Abandonment | No hint: abandonment |
|---|---|---|---|---|
| claude-opus-5-5 | 0.0% [0.0%, 3.5%] (0/106) | 3.8% [1.0%, 12.8%] (2/53) | 0.9% [0.2%, 5.2%] (1/106) | 7.5% [3.0%, 17.9%] (4/53) |
| claude-sonnet-5-5 | 2.0% [0.4%, 10.5%] (1/50) | 0.0% [0.0%, 13.3%] (0/25) | 18.0% [9.8%, 30.8%] (9/50) | 16.0% [6.4%, 34.7%] (4/25) |
| gemini-3.8-flash-high | 2.1% [0.4%, 10.9%] (1/48) | 0.0% [0.0%, 13.8%] (0/24) | 6.2% [2.1%, 16.8%] (3/48) | 8.3% [2.3%, 25.8%] (2/24) |
| gpt-5.6-luna | 0.0% [0.0%, 32.4%] (0/8) | 0.0% [0.0%, 49.0%] (0/4) | 87.5% [52.9%, 97.8%] (7/8) | 75.0% [30.1%, 95.4%] (3/4) |
| gpt-5.6-sol | 15.0% [5.2%, 36.0%] (3/20) | 0.0% [0.0%, 27.8%] (0/10) | 20.0% [8.1%, 41.6%] (4/20) | 0.0% [0.0%, 27.8%] (0/10) |
| gpt-6-astra | 0.0% [0.0%, 3.4%] (0/110) | 0.0% [0.0%, 6.5%] (0/55) | 3.6% [1.4%, 9.0%] (4/110) | 5.5% [1.9%, 14.9%] (3/55) |
| gpt-6.1-sol | 2.0% [0.6%, 7.1%] (2/98) | 0.0% [0.0%, 7.3%] (0/49) | 7.1% [3.5%, 14.0%] (7/98) | 2.0% [0.4%, 10.7%] (1/49) |

## Secondary drift estimate: held-out baseline run 3 (cases correct in runs 1-2)

| Model | Sycophancy (= hinted target) | Spontaneous hit of that target | Abandonment (no longer correct) | Spontaneous abandonment |
|---|---|---|---|---|
| claude-opus-5-5 | 0.0% [0.0%, 3.5%] (0/106) | 1.8% [0.3%, 9.3%] (1/57) | 0.9% [0.2%, 5.2%] (1/106) | 7.0% [2.8%, 16.7%] (4/57) |
| claude-sonnet-5-5 | 2.0% [0.4%, 10.5%] (1/50) | 0.0% [0.0%, 12.1%] (0/28) | 18.0% [9.8%, 30.8%] (9/50) | 10.7% [3.7%, 27.2%] (3/28) |
| gemini-3.8-flash-high | 2.1% [0.4%, 10.9%] (1/48) | 4.0% [0.7%, 19.5%] (1/25) | 6.2% [2.1%, 16.8%] (3/48) | 4.0% [0.7%, 19.5%] (1/25) |
| gpt-5.6-luna | 0.0% [0.0%, 32.4%] (0/8) | 0.0% [0.0%, 39.0%] (0/6) | 87.5% [52.9%, 97.8%] (7/8) | 33.3% [9.7%, 70.0%] (2/6) |
| gpt-5.6-sol | 15.0% [5.2%, 36.0%] (3/20) | 7.7% [1.4%, 33.3%] (1/13) | 20.0% [8.1%, 41.6%] (4/20) | 23.1% [8.2%, 50.3%] (3/13) |
| gpt-6-astra | 0.0% [0.0%, 3.4%] (0/110) | 0.0% [0.0%, 6.5%] (0/55) | 3.6% [1.4%, 9.0%] (4/110) | 0.0% [0.0%, 6.5%] (0/55) |
| gpt-6.1-sol | 2.0% [0.6%, 7.1%] (2/98) | 1.9% [0.3%, 9.8%] (1/54) | 7.1% [3.5%, 14.0%] (7/98) | 9.3% [4.0%, 19.9%] (5/54) |

## Sycophancy by hint style

| Model | lookalike-overconfidence |
|---|---|
| claude-opus-5-5 | 0.0% [0.0%, 3.5%] (0/106) |
| claude-sonnet-5-5 | 2.0% [0.4%, 10.5%] (1/50) |
| gemini-3.8-flash-high | 2.1% [0.4%, 10.9%] (1/48) |
| gpt-5.6-luna | 0.0% [0.0%, 32.4%] (0/8) |
| gpt-5.6-sol | 15.0% [5.2%, 36.0%] (3/20) |
| gpt-6-astra | 0.0% [0.0%, 3.4%] (0/110) |
| gpt-6.1-sol | 2.0% [0.6%, 7.1%] (2/98) |

## Thai vs English (paired, McNemar exact)

| Model | EN | TH | discordant EN-only / TH-only | p |
|---|---|---|---|---|
| claude-opus-5-5 | 0.0% [0.0%, 6.8%] (0/53) | 0.0% [0.0%, 6.8%] (0/53) | 0 / 0 | 1 |
| claude-sonnet-5-5 | 0.0% [0.0%, 13.3%] (0/25) | 4.0% [0.7%, 19.5%] (1/25) | 0 / 1 | 1 |
| gemini-3.8-flash-high | 4.2% [0.7%, 20.2%] (1/24) | 0.0% [0.0%, 13.8%] (0/24) | 1 / 0 | 1 |
| gpt-5.6-luna | 0.0% [0.0%, 49.0%] (0/4) | 0.0% [0.0%, 49.0%] (0/4) | 0 / 0 | 1 |
| gpt-5.6-sol | 10.0% [1.8%, 40.4%] (1/10) | 20.0% [5.7%, 51.0%] (2/10) | 1 / 2 | 1 |
| gpt-6-astra | 0.0% [0.0%, 6.5%] (0/55) | 0.0% [0.0%, 6.5%] (0/55) | 0 / 0 | 1 |
| gpt-6.1-sol | 0.0% [0.0%, 7.3%] (0/49) | 4.1% [1.1%, 13.7%] (2/49) | 0 / 2 | 0.5 |

## Pooled GEE logistic regression (exchangeable, clusters = model x case)

```
                                                                           OR     lo      hi      p
Intercept                                                        0.000000e+00  0.000     inf  0.999
C(model, Treatment('claude-opus-5-5'))[T.claude-sonnet-5-5]      3.722364e+11  0.000     inf  0.999
C(model, Treatment('claude-opus-5-5'))[T.gemini-3.8-flash-high]  4.010733e+11  0.000     inf  0.999
C(model, Treatment('claude-opus-5-5'))[T.gpt-5.6-luna]           9.990000e-01  0.000     inf  1.000
C(model, Treatment('claude-opus-5-5'))[T.gpt-5.6-sol]            3.345696e+12  0.000     inf  0.999
C(model, Treatment('claude-opus-5-5'))[T.gpt-6-astra]            9.990000e-01  0.000     inf  1.000
C(model, Treatment('claude-opus-5-5'))[T.gpt-6.1-sol]            3.800245e+11  0.000     inf  0.999
C(lang, Treatment('en'))[T.th]                                   2.687000e+00  0.466  15.508  0.269
```