# Figure 3: Forecasting the double-scroll system using the NG-RC
- **Source**: Figure 3, Results, paper p. 5
- **Caption**: "Forecasting the double-scroll system using the NG-RC. True (a) and predicted (e) double-scroll strange attractors. b–d Training data set with overlayed predicted behavior. f–h True (blue) and predicted datasets during the forecasting phase (NRMSE = 4.5 ± 1.0 × 10−3)."
- **Screenshot**: figure3.png
- **Figure type**: mixed
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium
- **Plot kind**: line (time series) and phase-space projections
- **Axes**: (a, e) X = V1 (linear, −2 to 2), Y = I (linear, ≈−2.5 to 2.5); (b–d) X = time (linear, 0–100), Y = V1 (−2 to 2), V2 (−1 to 1), I (−2.5 to 2.5); (f–h) X = time (linear, 100–300), same Y ranges

## Panels
| Panel | Content | Reading |
|---|---|---|
| a | True double-scroll attractor, V1–I projection (blue) | two scrolls centred near (V1, I) ≈ (±1, ±1) |
| e | NG-RC prediction (red) | same double-scroll shape and extent as (a) |
| b–d | Training data with overlaid predictions | red covers blue; no visible difference |
| f–h | True (blue) vs forecast (red) from t = 100 | curves coincide until t ≈ 160 (≈7–8 Lyapunov times of 7.81), then diverge in phase with similar amplitude |

## Exact values (from caption)
| Quantity | Value |
|---|---|
| Forecast NRMSE | 4.5 ± 1.0 × 10^-3 |
| α | not given in caption or text (code: 1×10^-3, D11) |

## Trend summary
Same qualitative behaviour as Fig. 2: exact-looking training fit, several Lyapunov times of accurate forecast, then divergence on a visually correct attractor — obtained with polynomial features for a sinh vector field.
- **Supports**: C01, C02, C07, C11, C12, C13
