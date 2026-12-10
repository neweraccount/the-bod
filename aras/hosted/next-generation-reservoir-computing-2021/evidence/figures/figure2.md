# Figure 2: Forecasting a dynamical system (Lorenz63) using the NG-RC
- **Source**: Figure 2, Results, paper p. 5
- **Caption**: "Forecasting a dynamical system using the NG-RC. True (a) and predicted (e) Lorenz63 strange attractors. b–d Training data set with overlayed predicted behavior with α = 2.5 × 10−6. The normalized root-mean-square error (NRMSE) over one Lyapunov time during the training phase is 1.06 ± 0.01 × 10−4, where the uncertainty is the standard error of the mean. f–h True (blue) and predicted datasets during the forecasting phase (NRMSE = 2.40 ± 0.53 × 10−3)."
- **Screenshot**: figure2.png
- **Figure type**: mixed
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium
- **Plot kind**: line (time series) and phase-space projections
- **Axes**: (a, e) X = x (linear, −20 to 20), Y = z (linear, ≈2 to 48); (b–d) X = time (linear, 0–10), Y = x (−20 to 20), y (≈−25 to 25), z (≈5 to 45); (f–h) X = time (linear, 10–30), same Y ranges

## Panels
| Panel | Content | Reading |
|---|---|---|
| a | True Lorenz63 attractor, x–z projection (blue) | two-lobed butterfly; z ≈5–45 |
| e | NG-RC autonomous prediction, x–z projection (red) | visually the same two-lobed shape and extent as (a) |
| b–d | Training data (blue) overlaid by NG-RC one-step predictions (red), 10 time units | red fully covers blue; no visible difference |
| f–h | True (blue) vs NG-RC forecast (red) from t = 10 | curves coincide until t ≈ 15.5–16 (≈5 Lyapunov times of 1.1), then diverge in phase while staying in the same amplitude range |

## Exact values (from caption)
| Quantity | Value |
|---|---|
| α | 2.5 × 10^-6 |
| Training NRMSE (caption: "over one Lyapunov time during the training phase"; see D03) | 1.06 ± 0.01 × 10^-4 |
| Forecast NRMSE | 2.40 ± 0.53 × 10^-3 |

## Trend summary
The training fit is visually perfect; the forecast tracks the truth for roughly five Lyapunov times and then diverges, as expected for a chaotic system, while the predicted attractor keeps the true attractor's shape (benchmarks 1 and 2). Note (D01): the pinned script that draws this figure sets the constant feature to 0 during forecasting, unlike the NRMSE script that produced the caption values.
- **Supports**: C01, C02, C11, C12
