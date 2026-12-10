# Supplementary Figure 6: NG-RC trained on noise-driven Lorenz63
- **Source**: Supplementary Figure 6, Supplementary Note 5, SI p. 9
- **Caption**: "Robustness of the NG-RC to noise. a) – d) Noisy training data. e)-h) NG-RC prediction compared to the noise-free ground-truth behavior."
- **Screenshot**: supplementary_figure6.png
- **Figure type**: mixed (attractor projections and time series)
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium
- **Plot kind**: (a, e) x–z phase portraits; (b–d, f–h) line time series
- **Axes**: (a, e) X = x (linear, ≈−20 to 20), Y = z (linear, ≈5 to 45); (b–d) X = time (linear, 0–10), Y = x (−20 to 20), y (−25 to 25), z (≈5 to 45); (f–h) X = time (linear, 10–30), same Y ranges; all linear

## Values (≈ read from the plot)
| Panel | Content | Reading |
|---|---|---|
| a | "noise-driven ground truth" attractor (blue) | Two-wing Lorenz attractor, thickened by noise |
| b–d | "noise-drive training phase" (sic), 0–10 time units | NG-RC fit (red) overlays the training data |
| e | "NG-RC prediction" attractor (red) | Two-wing attractor of similar extent to (a) |
| f–h | "noise-free testing phase", 10–30 time units | Prediction (red) tracks the comparison trace (blue) until ≈t 13–15, then diverges; long-run statistics look similar |

Reported numbers (Supplementary Note 5): noise RMS 1 per variable, «about 12% of the typical root-mean-square values of each variable, which are equal to 7.9, 9.0, and 8.6 for x, y, and z»; ridge parameter «α = 1.4×10-2»; «RMSE = 1.34×10-2» (the code computes an NRMSE; see D05).

## Trend summary
The NG-RC trained on noisy data produces a forecast that stays close to the comparison trajectory for a few time units and keeps a Lorenz-like attractor afterwards. The paper concludes: «This low error indicates that the NG-RC learns the underlying deterministic system even when it is perturbed by substantial noise». Code note (D04): in the pinned script the "noise-free" comparison trajectory is generated with the noise-driven right-hand side (`lorenz`), while the noise-free function `lorenz_nn` is defined but unused; the blue trace in f–h may therefore not be noise-free. This is why C10 is recorded as a hypothesis. Code note (D01): the same script leaves the constant feature at 0 while forecasting (`:152`), and the reported error is computed from that forecast (`:180`).
- **Supports**: C10
