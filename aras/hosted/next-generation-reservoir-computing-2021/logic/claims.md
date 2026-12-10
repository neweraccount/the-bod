# Claims

Conventions. Paper quotes are from `fulltext.xml` (whitespace normalised; superscripts flattened,
so «10−4» means 10^-4). Supplementary quotes are from the Supplementary Information PDF
(`41467_2021_25801_MOESM1_ESM.pdf`, "SI p. N"). Repo references are `path:line` at commit
`8516a6ba47eb627212437e3d842c76074fd68399` of `quantinfo/ng-rc-paper-code`. Text marked
*ARA interpretation* is the compiler's synthesis, not a sentence the paper states. Discrepancy IDs
(D01–D16) refer to [solution/constraints.md](solution/constraints.md#paper-code-and-internal-discrepancies).

## C01: Delay taps plus low-order monomials, fitted linearly, can stand in for a reservoir as a short-term forecaster of low-dimensional chaotic flows
- **Statement**: A feature vector made only of a few time-delayed observations of the state and the unique low-order monomials of those observations, with a linear output layer fitted by ridge regression to the one-step increment, can be run autonomously as a short-term forecaster of a low-dimensional chaotic flow; no recurrent network or random matrix is needed. The paper describes the forecasting quality as «comparable to an optimized traditional RC» (its wording) — a comparison with values reported in the literature, not a head-to-head run.
- **Conditions**: Shown for two noise-free simulated 3-variable systems (Lorenz63, double-scroll), d = 3, k = 2, s = 1, quadratic (Lorenz63) or odd cubic (double-scroll) features, 400 training points, a single ridge parameter per task. Forecast accuracy is quantified only as NRMSE over the first Lyapunov time (mean over 10 training segments) plus visual inspection; the "~5 Lyapunov times" horizon is a statement about the Lorenz63 plot. Not tested: higher-dimensional or spatiotemporal systems, measured (noisy) data other than SI Note 5, other polynomial orders or k values, and any traditional RC trained on the same data.
- **Sources**:
  - 400 ← paper p. 4, Results «which consists of 400 data points for each variable with dt = 0.025, k = 2, and s = 1» [input]
  - 28 ← paper p. 4, Results «Here, Ototal has 28 components and Wout has dimension (3 × 28)» [input]
  - 2.5×10^-6 ← paper p. 5, Fig. 2 caption «b–d Training data set with overlayed predicted behavior with α = 2.5 × 10−6» [input]; repo LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:28 «ridge_param = 2.5e-6» [input]
  - 2.40 ± 0.53 × 10^-3 ← paper p. 5, Fig. 2 caption «f–h True (blue) and predicted datasets during the forecasting phase (NRMSE = 2.40 ± 0.53 × 10−3)» [result]
  - ~5 ← paper p. 4, Results «The NG-RC forecasts well out to ~5 Lyapunov times.» [result]
  - 62 ← paper p. 4, Results «with d = 3, k = 2, and s = 1 for a total of 62 features in Ototal» [input]
  - 4.5 ± 1.0 × 10^-3 ← paper p. 5, Fig. 3 caption «f–h True (blue) and predicted datasets during the forecasting phase (NRMSE = 4.5 ± 1.0 × 10−3)» [result]
  - 100s to 1000s ← paper p. 4, Results «comparable to an optimized traditional RC3,12,14 with 100s to 1000s of reservoir nodes» [result]
- **Status**: supported (for the two systems and settings above; the comparison with traditional RCs is indirect)
- **Falsification criteria**: Running the pinned NRMSE scripts (`LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py`, `DoubleScrollNVAR-RK23.py`) with the stated settings gives a mean one-Lyapunov-time test NRMSE above 1×10^-2 for Lorenz63 or above 2×10^-2 for the double-scroll (about 4× the reported values); or, in a head-to-head test on the same 400-point training sets, an optimized traditional RC has a mean test NRMSE less than half the NG-RC's (the "comparable" framing would then fail).
- **Proof**: [E01, E02]
- **Evidence basis**: Fig. 2f–h and Fig. 3f–h show forecasts tracking the true trajectories for several Lyapunov times before diverging; the captions report test NRMSE (mean ± standard error over 10 training segments per the code, `npts=10`). Exact values in [evidence/results/reported_metrics.md](../evidence/results/reported_metrics.md). The figure-producing Lorenz63 script drops the constant feature during forecasting (D01); the reported NRMSE comes from a separate script that keeps it.
- **Dependencies**: none
- **Tags**: forecasting, NVAR, NG-RC, Lorenz63, double-scroll, ridge regression

## C02: Iterating the learned one-step map reproduces the attractor's long-term invariant structure closely but not exactly
- **Statement**: When the trained NG-RC is run autonomously for long times, its trajectory reproduces invariant features of the true attractor — overall attractor shape, locations of the unstable steady states (USSs), and (for Lorenz63) the z return map — even after the short-term forecast has diverged; the agreement is close but the paper notes that the NG-RC return map «does not line up precisely with the true Lorenz63 return map».
- **Conditions**: Lorenz63 (USSs and return map) and double-scroll (USSs only) with the C01 settings; return map from one 1,000-time-unit free run; USS distances are means ± standard error over 10 training segments in a unit-variance-scaled space. Attractor similarity in Figs 2e/3e is qualitative («a qualitative inspection»). Not tested: Lyapunov spectra, invariant measures, or other climate statistics.
- **Sources**:
  - 1.2±1.4×10^-3, 12.1±3.1×10^-4, 7.6±1.5×10^-4 ← SI p. 1, Supplementary Note 1 «is 1.2±1.4×10-3, and the distance between the predicted and true positive (negative) USS is 12.1±3.1×10-4 (7.6±1.5×10-4)» [result]
  - 2.1±0.2×10^-3 ← SI p. 2, Supplementary Note 1 «The L2 distance from the true non-zero positive USS, calculated in a uniformly scaled space where the double-scroll system has unit variance, is 2.1±0.2×10-3.» [result]
  - 1,000 ← SI p. 2, Supplementary Note 1 «For both the NG-RC and Lorenz63, we look for maxima in window of 1,000 time units.» [input]; repo LorenzConstLinQuadraticNVARtimedelayReturnMap-RK23.py:38 «testtime=1000.» [input]
  - 10 time units / 400 ← SI p. 2 «even when the NG-RC is trained for only 10 time units (400 total data points)» [input]
- **Status**: supported (with the paper's own qualification that the return maps differ on close inspection)
- **Falsification criteria**: With the pinned scripts, the mean normalised L2 distance between predicted and true non-zero USSs exceeds 1×10^-2 (about 5–10× the reported values) for either system, or the NG-RC free run leaves the attractor region (|z| > 50 for Lorenz63) within the 1,000-time-unit window; or, for the Lorenz63 z return map from `LorenzConstLinQuadraticNVARtimedelayReturnMap-RK23.py`, the NG-RC's M_{i+1} at matched M_i (both maps interpolated over their common M_i range) differs from the true map's by more than 0.3 on average, about 2% of the map's ≈30–46.5 M_{i+1} range (*ARA interpretation*: the offsets visible in the Supplementary Figure 1b zoom are ≈0.05 or less).
- **Proof**: [E01, E02, E04]
- **Evidence basis**: Fig. 2e vs 2a and Fig. 3e vs 3a (visual); Supplementary Figure 1 (return maps overlap at full scale, small offsets in the zoom); Supplementary Note 1 USS distances. The zero USS of Lorenz63 has a standard error larger than its mean (1.2±1.4×10^-3).
- **Dependencies**: C01
- **Tags**: climate, attractor reconstruction, unstable steady states, return map

## C03: For the Lorenz63 forecasting task the test error saturates after a few hundred training points
- **Statement**: In the Lorenz63 forecasting task, the NG-RC's one-Lyapunov-time test error is large and variable at the smallest training sizes tested and stops improving after a few hundred points.
- **Conditions**: Lorenz63 only, dt = 0.025, k = 2, quadratic features, α fixed at 2.5×10^-6, training sizes 160–960 points, 20 temporal segments per size. The paper states the saturation point («Around 250») by reading its own plot; no sweep exists for the double-scroll or inference tasks. Two further statements in SI Note 4 are the authors' and are not shown by any filed evidence, so they are not part of this supported claim: that at low data «there is greater sensitivity to changes in α» (no α sweep is plotted; Supplementary Figure 5 uses one α), and that «the return map ... is more sensitive to the training data set size» than NRMSE (no return map versus training size is shown). The required size also depends on dt (SI Note 4).
- **Sources**:
  - 20 / 2.5×10^-6 ← SI p. 8, Supplementary Note 4 «averaged over 20 different temporal segments, for α=2.5×10-6 for all cases» [input]; repo LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py:22 «npts=20» [input]
  - 250 ← SI p. 8, Supplementary Note 4 «Around 250 training data points, the error saturates, indicating that no more data is needed for good, generalized performance.» [result]
  - 400 ← SI p. 8 «we find small, improved performance beyond the 400-point set used in the main text» [result]
  - 4 and 24 time units (160–960 points) ← repo LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py:26 «start_train=4.» and :27 «end_train=24.» with :31 «dt=0.025» [input]
- **Status**: supported (Lorenz63 forecasting only)
- **Falsification criteria**: Re-running `LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py` gives a mean test NRMSE at 600–960 points that is lower than the value at 240–320 points by more than a factor of 2, i.e. no saturation near 250 points.
- **Proof**: [E05]
- **Evidence basis**: Supplementary Figure 5 (NRMSE ≈0.019 at the smallest size with error bars ≈±0.011, dropping to ≈0.003–0.006 from ≈240 points onward). See [evidence/figures/supplementary_figure5.md](../evidence/figures/supplementary_figure5.md).
- **Dependencies**: C01
- **Tags**: data efficiency, training set size, Lorenz63

## C04: The training data needed scales with the number of unknown output weights (authors' hypothesis)
- **Statement**: The authors hypothesise that the minimum training-set size is about the number of unknown fit parameters (features × forecast dimension), and «believe that the training data set size is reduced precisely because there are fewer fit parameters». A compact explicit feature vector therefore needs far less data than a large reservoir readout.
- **Conditions**: Stated as a hypothesis/belief, without an analytic derivation («We do not yet have an analytic expression for predicting the required training data set size»). The only test is the Lorenz63 sweep (C03), where the error saturates at about 3× the 84-parameter count (*ARA interpretation*: 250/84 ≈ 3.0). The comparison with ref. 14 (12,000 parameters) is a parameter count, not a measured data requirement for that RC.
- **Sources**:
  - 84 / 12,000 ← SI p. 8, Supplementary Note 4 «For the NG-RC and the Lorenz63 task, this is 84 (see Supplementary Table 1), whereas it is 12,000 for Ref. 14.» [input]
  - 3 ← SI p. 8 «the number of features times the dimension of the forecasted system (3 in our examples)» [input]
  - 250 ← SI p. 8 «Around 250 training data points, the error saturates» [result]
- **Status**: hypothesis
- **Falsification criteria**: For NG-RCs of different sizes on the same system (e.g. Lorenz63 with k = 2 quadratic, 84 unknowns, vs k = 3 quadratic, 3 × 55 = 165 unknowns), the training size at which test NRMSE saturates does not increase with the unknown count (ratio of saturation sizes below 1.2 when the unknown count roughly doubles).
- **Proof**: [E05, E06]
- **Evidence basis**: SI Note 4 argument plus Supplementary Figure 5; Supplementary Table 1 (N_total = 28 for NG-RC vs 100, 300, 4,000 for refs 12, 3, 14). Discussion p. 6: «We believe that the training data set size is reduced precisely because there are fewer fit parameters.»
- **Dependencies**: C03
- **Tags**: data efficiency, parameter count, hypothesis

## C05: A feature vector that is an explicit function of a finite delay window needs only s·k warm-up samples
- **Statement**: Because each NG-RC feature is computed directly from the current and k−1 earlier samples spaced by s, the model has no internal state to wash out; its warm-up is the s·k samples needed to fill the first feature vector, whereas a recurrent reservoir needs a transient long enough that its state forgets the initial condition.
- **Conditions**: Follows from the construction (Eq. 5). The traditional-RC warm-up figures are literature values for the same tasks (refs 12, 14), and the paper's general statement was qualified in review: the authors agree it «depends on the traditional RC metaparameters» (Peer Review File p. 8). The pinned scripts additionally skip the first 5 time units of each simulated trajectory before training (`warmup = 5.`); that offset is not an NG-RC requirement (D12).
- **Sources**:
  - two ← paper p. 3 «For example, with s = 1 and k = 2 as used for some examples below, only two warm-up data points are needed.» [input]
  - 10^3 to 10^5 ← paper p. 3 «A typical warm-up time in traditional RC for the same task can be upwards of 103 to 105 data points12,14.» [input]
  - 2 / 1,000 / 10^5 ← SI p. 8, Supplementary Table 1 rows NG-RC «2», Ref. 12 «1,000», Ref. 14 «105» (M_warmup column) [input]
- **Status**: supported
- **Falsification criteria**: An NG-RC built per Eq. 5 whose forecast depends on samples earlier than s·k steps before the first prediction (i.e. changing any earlier sample changes the first predicted point) — which would contradict the construction. For the comparative half: on the same Lorenz63 data, a traditional RC (e.g. as in ref. 12, N = 100) with metaparameters chosen for fast washout reaches a one-Lyapunov-time test NRMSE within a factor of 2 of the NG-RC's with a warm-up of fewer than 50 samples (SI Table 1 lists 1,000 for ref. 12) — which would show that the long transient is a metaparameter choice rather than a requirement of recurrent reservoirs for this task.
- **Proof**: [E01, E06]
- **Evidence basis**: Eq. 5 and the paragraph after it (p. 3); Supplementary Tables 1–2 (M_warmup); repo forecasting scripts start the feature vector from `x[:,warmup_pts-1]`, which holds only the current and previous sample for k = 2.
- **Dependencies**: none
- **Tags**: warm-up, data efficiency

## C06: Training cost is dominated by ridge regression over the feature vector, so the NG-RC's estimated advantage shrinks as polynomial order raises the feature count
- **Statement**: In an operation-count estimate (not a wall-clock benchmark), the NG-RC's cost is dominated by the ridge regression, O(M_train N_total^2), with no reservoir to iterate; the paper estimates it is tens to over a million times cheaper than published traditional RCs for one metaparameter setting, and the advantage is smaller for the double-scroll task, where cubic features enlarge the feature vector.
- **Conditions**: Estimates for a single set of metaparameters; ignores the cost of special-function evaluations, assumes no sparse-matrix overhead, and uses literature values for the traditional RCs (refs 3, 12, 14). The traditional-RC cost of metaparameter optimisation is argued, not quantified. The range for ref. 12 is quoted as «~33–162» in the main text but «33-163» in Supplementary Table 1 (D06), the SI text calls the Lorenz63 readout «quartic» (D07), and the upper ends 163 and 41 and the lower end 8 could not be reproduced by the ARA from the stated formula and table values (D08). The only measured timing in the paper is «<10 ms» training for Lorenz63, and the pinned forecasting scripts contain no timer (D13).
- **Sources**:
  - ~33–162, over 10^6 ← paper p. 6, Discussion «the NG-RC is ~33–162 times less costly to simulate than a typical already efficient traditional RC12, and over 106 times less costly for a high-accuracy traditional RC14 for a single set of metaparameters» [result]
  - 8–41 ← paper p. 6, Discussion «the improvement is a more modest factor of 8–41 than a typical efficient traditional RC12 for a single set of metaparameters» [result]
  - 33-163, 1.5×10^3, 3.2×10^6 ← SI p. 8, Supplementary Table 1, speed-up column «33-163», «1.5×103», «3.2×106» [result]
  - 28 / 62 ← SI p. 8, Supplementary Tables 1 and 2, N_total for NG-RC «28» and «62» [input]
  - <10 ms ← paper p. 4 «The training compute time is <10 ms using Python running on a single-core desktop processor (see Methods).» [result]
- **Status**: supported (as an estimate; see D06–D08 and D13)
- **Falsification criteria**: A wall-clock comparison on the same hardware, training data and single metaparameter set shows a traditional RC as in ref. 12 (N = 100, σ_r = 0.01–0.05, 1,000 warm-up + 1,000 training steps) training in less than 10× the NG-RC's time for Lorenz63; or the double-scroll NG-RC's relative advantage is larger than the Lorenz63 one.
- **Proof**: [E06]
- **Evidence basis**: Supplementary Note 3 and Supplementary Tables 1–2. *ARA interpretation* of the recomputation: with cost = σ_r(M_warmup+M_train)N_total^2 + M_train N_total^2 for the traditional RC and M_train N_total^2 for the NG-RC, the Ref. 3 row gives ≈1,464 (table 1.5×10^3), the Ref. 14 row ≈3.22×10^6 (table 3.2×10^6) and the Ref. 12 Lorenz63 row ≈32.5–35.1 (table 33-163); see D08.
- **Dependencies**: C05
- **Tags**: computational complexity, cost estimate, scaling

## C07: A low-order odd-monomial feature set without a constant was enough to forecast a non-polynomial, odd-symmetric vector field, and places the zero steady state exactly by construction
- **Statement**: With linear plus cubic monomials only and no constant term — the paper's choice for an odd-symmetric, zero-mean attractor, made «To respect these characteristics» — a polynomial NG-RC forecast a system whose vector field contains a sinh nonlinearity, with what the paper calls «similar predictive ability» to the Lorenz63 task. Because every feature is odd, the model is odd-symmetric and predicts the zero unstable steady state exactly (the paper's stated reason). The paper compares no other feature set, so whether matching the symmetry is what makes the forecast work is recorded separately as hypothesis C13.
- **Conditions**: One system (double-scroll circuit, Eq. 8, with the stated parameters), d = 3, k = 2, s = 1, 62 features, 400 training points with dt = 0.25. The ridge parameter is not given in the paper; the code uses 1×10^-3 (D11). Whether a full cubic set with even terms and a constant would do better or worse is not tested (C13).
- **Sources**:
  - 62 ← paper p. 4 «with d = 3, k = 2, and s = 1 for a total of 62 features in Ototal» [input]
  - 4.5 ± 1.0 × 10^-3 ← paper p. 5, Fig. 3 caption «(NRMSE = 4.5 ± 1.0 × 10−3)» [result]
  - 2.1±0.2×10^-3 ← SI p. 2 «is 2.1±0.2×10-3» [result]
  - 1×10^-3 ← repo DoubleScrollNVAR-RK23.py:57 «ridge_param = 1.e-3» [input]
- **Status**: supported (single system; shows that this configuration worked, not why — see C13)
- **Falsification criteria**: With the pinned `DoubleScrollNVAR-RK23.py`, the predicted zero USS differs from the origin by more than numerical round-off (normalised distance > 1×10^-8), or the mean one-Lyapunov-time test NRMSE exceeds 2×10^-2.
- **Proof**: [E02, E04]
- **Evidence basis**: Eq. 10 and the sentence before it (p. 4: «the attractor has odd symmetry and has zero mean for all variables ... To respect these characteristics»); SI p. 2 «Because the NG-RC for this task has only odd polynomial powers and no constant term, it is symmetric about the origin and predicts the zero USS exactly.»; Fig. 3.
- **Dependencies**: C01, C02
- **Tags**: symmetry, feature design, non-polynomial vector field, double-scroll

## C08: The trained output weights encode the finite-step flow, not the vector field
- **Statement**: Trained to predict one-step increments, the NG-RC's output weights include many substantial terms on monomials that do not appear in the ODE right-hand side; the readout therefore represents the flow (the finite-time map) rather than the vector field, unlike vector-field identification methods such as least-squares/LASSO model discovery.
- **Conditions**: Shown by weight plots for the Lorenz63 forecasting task (k = 2, quadratic, α = 2.5×10^-6); the SI states the weights «vary smoothly with the regularization parameter α over the range we consider». The paper's own wording is mixed: Methods say the NG-RC «learns simultaneously the vector field and an efficient one-step-ahead integrator», the Discussion says «the NG-RC-learned flow is different from the vector field». Not shown for the double-scroll task: the main text says its W_out components are in Supplementary Note 2, but that note contains only the Lorenz63 forecasting and inference weights (D16).
- **Sources**: none numeric (qualitative weight comparison).
- **Status**: supported (Lorenz63 forecasting task)
- **Falsification criteria**: Re-training with `LorenzQuadraticNVARtimedelayWout-RK23.py` (pinned settings) gives, in every row of W_out, weights on monomials absent from Eq. 7 that are all below 5% of the largest weight in that row — i.e. the readout collapses onto the vector-field terms.
- **Proof**: [E07]
- **Evidence basis**: Supplementary Figures 2 and 3 (digitized estimates): in the [W_out]_z column the largest-magnitude bars are the blue (not-in-vector-field) cross-delay terms x(t)y(t−dt) ≈+0.40 and x(t−dt)y(t−dt) ≈−0.32, larger than the red x(t)y(t) term ≈−0.24; in [W_out]_x the blue x(t−dt) bar ≈−0.84 is as large as the red x(t) bar ≈+0.76; in [W_out]_y the blue x(t)x(t−dt) bar ≈−0.69 is the second largest after red x(t) ≈+1.28. Discussion p. 6.
- **Dependencies**: C01
- **Tags**: interpretability, flow vs vector field, output weights

## C09: Delay taps spaced several steps apart were enough for a linear readout to infer an unobserved variable from observed ones
- **Statement**: With delayed copies of the observed variables spaced by a skip (s > 1), chosen «as informed by Takens' embedding theorem», in the same constant + linear + quadratic feature vector, a ridge-regressed readout reconstructed an unobserved variable (Lorenz63 z from x and y) with test error of the same order as training error after training on a short data set. The paper does not compare the skip with s = 1, so whether the skip is what carries the embedding is recorded separately as hypothesis C14.
- **Conditions**: Lorenz63 only; k = 4, s = 5, dt = 0.05, α = 0.05, 45 features, noise-free data, z supplied as the regression target during training only. The paper describes the task as inferring the «next-step-ahead prediction» of one variable, but the code infers z at the same time step as the newest x, y tap (D14). The test NRMSE (1.75 ± 0.3 × 10^-2) is about 1.8× the training NRMSE (9.5 ± 0.1 × 10^-3), which the paper calls «nearly identical». The largest output weight is the constant term c (SI Fig. 4).
- **Sources**:
  - k = 4, s = 5, dt = 0.05 ← paper p. 5 «Here, we use k = 4 and s = 5 with dt = 0.05» [input]
  - 400 ← paper p. 5–6 «a short training data set of only 400 points is enough to obtain good performance» [input]
  - 45 ← paper p. 6 «the total feature vector has 45 components and hence Wout has dimension (1 × 45)» [input]
  - 9.5 ± 0.1 × 10^-3, α = 0.05 ← paper p. 6, Fig. 4 caption «(NRMSE = 9.5 ± 0.1 × 10−3 using α = 0.05)» [result]
  - 1.75 ± 0.3 × 10^-2 ← paper p. 6, Fig. 4 caption «(NRMSE = 1.75 ± 0.3 × 10−2)» [result]
  - α = 0.05 ← repo LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:37 «ridge_param = .05» [input]
- **Status**: supported (single system, single setting; shows that this configuration worked, not why — see C14)
- **Falsification criteria**: Re-running `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py` gives a mean test NRMSE (normalised by the standard deviation of z) above 5×10^-2, or above 5× the training NRMSE. (The s = 5 vs s = 1 contrast tests hypothesis C14, not this claim.)
- **Proof**: [E03, E07]
- **Evidence basis**: Fig. 4 (purple overlay in c and f), Supplementary Figure 4 (constant c ≈3.7 dominates; other weights ≤ ≈0.25 in magnitude). Takens' embedding (ref. 29) is cited as the motivation for s > 1.
- **Dependencies**: none
- **Tags**: inference, observer, delay embedding, Takens

## C10: Increasing the ridge parameter lets the NG-RC trained on noise-driven data recover the deterministic dynamics (hypothesis: the pinned code's comparison is not noise-free)
- **Statement**: The paper reports that when Lorenz63 is driven by strong additive noise, an NG-RC with a larger ridge parameter learns «the equivalent noise-free system», attributing the noise tolerance to regularisation. The ARA records this as a hypothesis because the pinned code compares the forecast with a trajectory integrated with the noisy right-hand side, not a noise-free one (D04).
- **Conditions**: One noise realisation (seed 1), noise rms 1 (about 12% of the variable rms), α = 1.4×10^-2 chosen «to obtain good generalization», one training segment, error over one Lyapunov time. The error metric is called «RMSE» in SI Note 5 but the code computes a normalised RMSE (D05). The forecast from which the reported error is computed (`LorenzConstLinQuadraticNVAR-Noise.py:180`) leaves the constant feature at 0 (`:152`), although training uses 1 (D01); no weight plot is given for this α = 1.4×10^-2 model, so the size of that effect is not known. Not tested: other noise levels, measurement (observation) noise, or how α should scale with noise.
- **Sources**:
  - 1 / 12% / 7.9, 9.0, 8.6 ← SI p. 9, Supplementary Note 5 «with a root-mean-square value of 1. This noise level is about 12% of the typical root-mean-square values of each variable, which are equal to 7.9, 9.0, and 8.6 for x, y, and z, respectively.» [input]
  - 1.4×10^-2 ← SI p. 9 «we find that we need to increase the ridge parameter to α = 1.4×10-2» [input]; repo LorenzConstLinQuadraticNVAR-Noise.py:57 «ridge_param = 1.4e-2» [input]
  - 1.34×10^-2 ← SI p. 9 «find that the RMSE = 1.34×10-2» [result]
  - seed 1 ← repo LorenzConstLinQuadraticNVAR-Noise.py:64 «rng = np.random.default_rng(seed=1)» [input]
- **Status**: hypothesis
- **Falsification criteria**: After correcting the comparison trajectory to the noise-free Lorenz63 (`lorenz_nn` in the pinned script) and setting the forecast's constant feature to 1 as in training (D01), the one-Lyapunov-time NRMSE at α = 1.4×10^-2 is no lower than at α = 2.5×10^-6, or exceeds 5×10^-2.
- **Proof**: [E08]
- **Evidence basis**: Supplementary Figure 6 (training fit to noisy data; forecast vs comparison trajectory); Discussion p. 6 «we observe that the NG-RC learns the equivalent noise-free system as long as α is increased demonstrating the importance of regularization».
- **Dependencies**: C01
- **Tags**: noise robustness, regularisation, ridge parameter

## C11: With the training window and time step scaled to the Lyapunov time, the same short training budget gave forecasts of similar quality for a second, slower system
- **Statement**: For the double-scroll system, whose Lyapunov time is several-fold longer than Lorenz63's, the paper lengthened the training time and the sample step together so that training covered a similar number of Lyapunov times with the same number of points and the same two-tap delay structure as for Lorenz63; with this setting (and odd cubic instead of quadratic features) the NG-RC showed what the paper calls «similar predictive ability» on both systems. The paper presents the scaling as a design choice and does not test it, so the general rule that matching Lyapunov-time coverage is what lets a small budget transfer across time scales is recorded separately as hypothesis C12 (*ARA interpretation*).
- **Conditions**: Two systems only (Lorenz63, double-scroll), with different polynomial feature sets, so the effect of the window/step scaling is not isolated from the feature change, and no double-scroll run without the scaling is reported. *ARA interpretation* of the numbers: Lorenz63 trains over 10/1.1 ≈ 9.1 Lyapunov times at 1.1/0.025 = 44 samples per Lyapunov time; double-scroll over 100/7.81 ≈ 12.8 Lyapunov times at 7.81/0.25 ≈ 31 samples per Lyapunov time. The paper calls the number of Lyapunov times «similar»; the dt choice is described in SI Note 4 as balancing two constraints but in the review response as chosen «merely to make a good figure» (D15). The double-scroll test NRMSE (4.5 ± 1.0 × 10^-3) is about 1.9× the Lorenz63 one (2.40 ± 0.53 × 10^-3) (*ARA interpretation*: 4.5/2.40 ≈ 1.9).
- **Sources**:
  - 1.1 ← paper p. 4 «the Lyapunov time for Eq. 7, which characterizes the divergence timescale for a chaotic system, is 1.1-time units» [input]
  - 7.81 ← paper p. 4 «which give a Lyapunov time of 7.81-time units» [input]
  - 10 to 100 ← paper p. 4 «we extend the training time of the NG-RC from 10 to 100 units to keep the number of Lyapunov times covered during training similar for both cases» [input]
  - dt = 0.25 ← paper p. 4 «To ensure a fair comparison to the Lorenz63 task, we set dt = 0.25.» [input]
  - dt = 0.025 ← paper p. 4 «400 data points for each variable with dt = 0.025» [input]
  - 400 ← paper p. 4 «the NG-RC uses 400 data points for each variable during training, exactly as in the Lorenz63 task» [input]
  - about 40 ← SI p. 9 «Our choice of dt, which gives about 40 points per Lyapunov time, balances these two constraints» (sentence begins on SI p. 8) [input]
  - 2.40 ± 0.53 × 10^-3 ← paper p. 5, Fig. 2 caption «(NRMSE = 2.40 ± 0.53 × 10−3)» [result]
  - 4.5 ± 1.0 × 10^-3 ← paper p. 5, Fig. 3 caption «(NRMSE = 4.5 ± 1.0 × 10−3)» [result]
- **Status**: supported (two systems; describes what was done and found, not why it worked)
- **Falsification criteria**: Re-running `DoubleScrollNVAR-RK23.py` with the pinned settings (100 training time units, dt = 0.25, 400 points) gives a mean one-Lyapunov-time test NRMSE above 1.2×10^-2, i.e. more than 5× the Lorenz63 value of 2.40×10^-3, so that the two forecasts would no longer be of similar quality.
- **Proof**: [E01, E02]
- **Evidence basis**: Results p. 4 (training-time and dt changes for the double-scroll; «the NG-RC shows similar predictive ability on the double-scroll system as in the Lorenz63 system»), Figs 2 and 3 (NRMSE of the same order), SI Note 4 on dt.
- **Dependencies**: C01
- **Tags**: sampling, Lyapunov time, data budget, double-scroll

## C12: Matching training-window coverage in Lyapunov times lets a fixed small data budget transfer across time scales (ARA hypothesis)
- **Statement**: *ARA interpretation*, not a sentence the paper states: holding the number of Lyapunov times covered by the training window roughly fixed, with a few tens of samples per Lyapunov time, is what lets the same small number of training points work for chaotic systems whose time scales differ. The paper gives the matching only as a design rationale («to keep the number of Lyapunov times covered during training similar for both cases») and reports the outcome (C11); it does not test the rule.
- **Conditions**: Generalised from two systems (Lorenz63, double-scroll) whose feature sets also differ, so the rule is confounded with the feature change. Supporting context, not a test: SI Note 4 says the required training size «also depends on the sampling step size dt», and the Lorenz63 training-size sweep (C03) varies the number of points at fixed dt only. The review response gives a different reason for the Lorenz63 dt (D15).
- **Sources**:
  - 10 to 100 ← paper p. 4 «we extend the training time of the NG-RC from 10 to 100 units to keep the number of Lyapunov times covered during training similar for both cases» [input]
- **Status**: hypothesis
- **Falsification criteria**: For the double-scroll system with the paper's features (`DoubleScrollNVAR-RK23.py`, α = 1×10^-3), training on 400 points at dt = 0.025 (10 time units, ≈1.3 Lyapunov times) gives a mean one-Lyapunov-time test NRMSE within a factor of 2 of the result with 400 points over 100 time units at dt = 0.25 — which would show that covering a similar number of Lyapunov times is not what lets the budget transfer.
- **Proof**: [E01, E02, E05]
- **Evidence basis**: Only indirect: C11 (the matched setting worked for both systems) and C03 (Lorenz63 error versus number of points at fixed dt). No experiment varies Lyapunov-time coverage at a fixed number of points.
- **Dependencies**: C11, C03
- **Tags**: sampling, Lyapunov time, data budget, transfer across systems, hypothesis, ARA interpretation

## C13: Matching the feature set to the attractor's odd symmetry is what lets the polynomial NG-RC forecast the double-scroll system (ARA hypothesis)
- **Statement**: *ARA interpretation*, not a sentence the paper states: for an odd-symmetric, zero-mean attractor, restricting the features to odd monomials with no constant term is what lets a low-order polynomial NG-RC forecast well, beyond fixing the zero steady state. The paper states the choice as a design rationale («To respect these characteristics») and shows that it worked (C07), but compares no other feature set.
- **Conditions**: One system (double-scroll, Eq. 8); the alternative (a full set with constant, linear, quadratic and cubic monomials; *ARA interpretation* of the count for d = 3, k = 2: 1 + 6 + 21 + 56 = 84 features) is not run in the paper or the pinned code. The exact zero USS follows from the construction and is part of C07, not of this hypothesis.
- **Sources**: none numeric (design rationale; see Evidence basis).
- **Status**: hypothesis
- **Falsification criteria**: With `DoubleScrollNVAR-RK23.py` changed to the full constant + linear + quadratic + cubic feature set (k = 2, s = 1, 400 points, dt = 0.25, α chosen from the same range of values for both sets), the mean one-Lyapunov-time test NRMSE over the same 10 segments is no higher than the odd-only set's (within one standard error).
- **Proof**: [E02, E04]
- **Evidence basis**: Eq. 10 and the sentence before it (p. 4); Fig. 3 and SI Note 1 show only the odd-only model.
- **Dependencies**: C07
- **Tags**: symmetry, feature design, double-scroll, hypothesis, ARA interpretation

## C14: Spacing the delay taps (s > 1) is what lets the readout infer the unobserved variable (ARA hypothesis)
- **Statement**: *ARA interpretation*, not a sentence the paper states: in the inference task, it is the skip between delay taps (s > 1), giving an embedding of the attractor over a longer look-back, that lets the linear-in-parameters readout reconstruct the unobserved variable; contiguous taps with the same number of taps would do markedly worse. The paper chose its skip «as informed by Takens' embedding theorem» and shows that it worked (C09), but reports no other skip.
- **Conditions**: Lorenz63 inference of z from x and y only (k = 4, dt = 0.05, α = 0.05, 400 training points). The review response says the chosen delay «is consistent with expectations if we were performing an embedding» (Peer Review File p. 5); no s = 1 run is reported in the paper or the pinned code.
- **Sources**: none numeric beyond the C09 setting.
- **Status**: hypothesis
- **Falsification criteria**: Re-running `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py` with s = 1 instead of s = 5 (k = 4, dt = 0.05, α = 0.05, same segments) gives a mean test NRMSE within one standard error of, or lower than, the s = 5 result.
- **Proof**: [E03]
- **Evidence basis**: Fig. 4 and SI Fig. 4 show only the s = 5 model; Takens' embedding (ref. 29) is the paper's stated motivation.
- **Dependencies**: C09
- **Tags**: inference, delay embedding, Takens, hypothesis, ARA interpretation
