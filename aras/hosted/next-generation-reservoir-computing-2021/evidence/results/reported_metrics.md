# Reported metrics

Every number the paper and its Supplementary Information report as a result, with its source, the quote, and the script in the pinned repository that produces it (commit 8516a6ba47eb627212437e3d842c76074fd68399; see src/artifacts.md). Script paths are relative to the repository root. Values are copied as printed; superscripts are flattened (for example «10−4» means 10^-4).

- **Source**: Paper (Results, Discussion, Methods; Figs 2–4 captions) and Supplementary Notes 1, 3, 4, 5
- **Extraction method**: exact_from_text
- **Reading confidence**: high

## Error measures (mean ± standard error of the mean)
| ID | Task | Metric | Value | Quote and location | Producing script |
|---|---|---|---|---|---|
| M01 | Lorenz63 forecasting | Training NRMSE | 1.06 ± 0.01 × 10^-4 | «The normalized root-mean-square error (NRMSE) over one Lyapunov time during the training phase is 1.06 ± 0.01 × 10−4, where the uncertainty is the standard error of the mean» (Fig. 2 caption) | `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py` (`npts=10` trials, `:22`; training NRMSE over the whole training window, `:148`, see D03) |
| M02 | Lorenz63 forecasting | Testing NRMSE (one Lyapunov time) | 2.40 ± 0.53 × 10^-3 | «f–h True (blue) and predicted datasets during the forecasting phase (NRMSE = 2.40 ± 0.53 × 10−3)» (Fig. 2 caption) | same script, `:174`, `lyaptime=1.104` (`:53`) |
| M03 | Double-scroll forecasting | Testing NRMSE (one Lyapunov time) | 4.5 ± 1.0 × 10^-3 | «(NRMSE = 4.5 ± 1.0 × 10−3)» (Fig. 3 caption) | `DoubleScrollNVAR-RK23.py` (`npts=10`, `:325`; `:149`; `lyaptime=7.8125`, `:33`) |
| M04 | Lorenz63 inference of z | Training NRMSE | 9.5 ± 0.1 × 10^-3 (α = 0.05) | «resulting in a purple trace (NRMSE = 9.5 ± 0.1 × 10−3 using α = 0.05)» (Fig. 4 caption) | `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py` (`npts=10`, `:22`; `:147`, normalised by std(z)) |
| M05 | Lorenz63 inference of z | Testing NRMSE | 1.75 ± 0.3 × 10^-2 | «resulting in a purple trace (NRMSE = 1.75 ± 0.3 × 10−2)» (Fig. 4 caption) | same script, `:150` (over the whole 45-time-unit test window, `testtime=45.` at `:50`) |
| M06 | Noise-driven Lorenz63 forecasting | Error vs comparison trajectory | 1.34 × 10^-2 | «find that the RMSE = 1.34×10-2» (SI Note 5) | `LorenzConstLinQuadraticNVAR-Noise.py:180` (an NRMSE over one Lyapunov time; see D04, D05), computed from a forecast that leaves the constant feature at 0 (`:152`; D01) |

## Attractor checks (distances in a space scaled to unit variance)
| ID | System | Quantity | Value | Quote and location | Producing script |
|---|---|---|---|---|---|
| M07 | Lorenz63 | L2 distance, predicted vs true zero USS | 1.2 ± 1.4 × 10^-3 | «the L2 distance from the zero USS ... is 1.2±1.4×10-3» (SI Note 1) | `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py` (`fsolve` at `:209-219`) |
| M08 | Lorenz63 | L2 distance, positive USS | 12.1 ± 3.1 × 10^-4 | «the distance between the predicted and true positive (negative) USS is 12.1±3.1×10-4 (7.6±1.5×10-4)» (SI Note 1) | same |
| M09 | Lorenz63 | L2 distance, negative USS | 7.6 ± 1.5 × 10^-4 | same sentence | same |
| M10 | Double-scroll | L2 distance, non-zero positive USS | 2.1 ± 0.2 × 10^-3 | «The L2 distance from the true non-zero positive USS ... is 2.1±0.2×10-3» (SI Note 1) | `DoubleScrollNVAR-RK23.py` (`fsolve` at `:193-203`) |
| M11 | Double-scroll | Zero USS | exact | «it is symmetric about the origin and predicts the zero USS exactly» (SI Note 1) | follows from the odd feature set (Eq. 10) |

*ARA note*: M07's standard error (1.4×10^-3) is larger than its mean (1.2×10^-3); the paper prints it this way.

## Model size, data and cost
| ID | Quantity | Value | Quote and location |
|---|---|---|---|
| M12 | Lorenz63 forecasting feature count | 28 (W_out 3 × 28) | «Here, Ototal has 28 components and Wout has dimension (3 × 28)» (Results) |
| M13 | Double-scroll feature count | 62 | «for a total of 62 features in Ototal» (Results) |
| M14 | Inference feature count | 45 (W_out 1 × 45) | «the total feature vector has 45 components and hence Wout has dimension (1 × 45)» (Results) |
| M15 | Training points, all three tasks | 400 per variable | «which consists of 400 data points for each variable» (Lorenz63); «the NG-RC uses 400 data points for each variable during training, exactly as in the Lorenz63 task» (double-scroll); «a short training data set of only 400 points» (inference) |
| M16 | Lorenz63 training compute time | <10 ms | «The training compute time is <10 ms using Python running on a single-core desktop processor (see Methods)» (Results). Not timed in the forecasting code (D13) |
| M17 | Lyapunov times | Lorenz63 1.1; double-scroll 7.81 time units | «the Lyapunov time for Eq. 7 ... is 1.1-time units»; «which give a Lyapunov time of 7.81-time units» (code: 1.104 and 7.8125) |
| M18 | Speed-up vs efficient traditional RC (ref. 12), Lorenz63 | ~33–162 (main text); 33-163 (SI Table 1) | «the NG-RC is ~33–162 times less costly to simulate than a typical already efficient traditional RC12» (Discussion); see D06, D08 |
| M19 | Speed-up vs high-accuracy traditional RC (ref. 14), Lorenz63 | over 10^6 (main text); 3.2×10^6 (SI Table 1) | «and over 106 times less costly for a high-accuracy traditional RC14» |
| M20 | Speed-up vs ref. 3, Lorenz63 | 1.5×10^3 | SI Table 1 |
| M21 | Speed-up vs ref. 12, double-scroll | 8–41 | «the improvement is a more modest factor of 8–41» (Discussion); SI Table 2; see D08 |
| M22 | Fit-parameter count (proposed lower bound on training size) | 84 for NG-RC Lorenz63; 12,000 for ref. 14 | «For the NG-RC and the Lorenz63 task, this is 84 (see Supplementary Table 1), whereas it is 12,000 for Ref. 14» (SI Note 4) |
| M23 | Training size at which test NRMSE saturates | about 250 points | «Around 250 training data points, the error saturates» (SI Note 4; review file says about 400, D15) |
| M24 | Points per Lyapunov time (Lorenz63) | about 40 | «Our choice of dt, which gives about 40 points per Lyapunov time» (SI Note 4) |
| M25 | Noise level (SI Note 5) | RMS 1 per variable, about 12% of the variables' RMS values 7.9, 9.0, 8.6 | «This noise level is about 12% of the typical root-mean-square values of each variable, which are equal to 7.9, 9.0, and 8.6 for x, y, and z, respectively» |
| M26 | Ridge parameters | Lorenz63 forecasting 2.5×10^-6; inference 0.05; noise task 1.4×10^-2; double-scroll not given (code 1×10^-3, D11) | Fig. 2 caption; Fig. 4 caption; SI Note 5 |

*ARA computations* (not in the paper): 84 = 28 × 3 (M12 × 3 outputs); 12,000 = 4,000 × 3 (SI Table 1 N_total for ref. 14 × 3). 1.1 / 0.025 = 44 points per Lyapunov time, consistent with «about 40». 7.81 / 0.25 ≈ 31 points per Lyapunov time for the double-scroll task.

## Re-run notes
The authors state that exact numbers «will vary slightly depending on the precise software used» (Methods; Python 3.7.9, NumPy 1.20.2, SciPy 1.6.2). The compile log records an informal re-run with newer library versions; those outputs are not sources for this artifact.
