# NG-RC metaparameters per task

Repo paths at commit `8516a6ba47eb627212437e3d842c76074fd68399`. "Paper" = main article.

## Task 1 — Lorenz63 forecasting (Fig. 2)

## Time step dt (Lorenz63 forecasting)
- **Value**: 0.025
- **Rationale**: about 40 points per Lyapunov time, balancing attractor coverage against the need for higher-order features (SI Note 4)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper (review response: «these parameters are not all that sensitive»)
- **Source**: paper p. 4 «400 data points for each variable with dt = 0.025»; `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:51`

## Number of delay taps k and spacing s (Lorenz63 forecasting)
- **Value**: k = 2, s = 1
- **Rationale**: Volterra series converges rapidly; multistep-integrator analogy (p. 3)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 4 «k = 2, and s = 1»; `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:71` (s = 1 is implicit: consecutive samples)

## Feature set (Lorenz63 forecasting)
- **Value**: constant + 6 linear + 21 quadratic = 28 components (Eq. 9); W_out 3 × 28
- **Rationale**: low-order polynomials suffice (p. 3)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 4 «Ototal has 28 components and Wout has dimension (3 × 28)»; `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:73-77`

## Ridge parameter α (Lorenz63 forecasting)
- **Value**: 2.5×10^-6
- **Rationale**: Not specified in paper (W_out «vary smoothly with the regularization parameter α over the range we consider», SI Note 2)
- **Search range**: Not specified in paper
- **Sensitivity**: greater sensitivity to α for small training sets (SI Note 4)
- **Source**: Fig. 2 caption «α = 2.5 × 10−6»; `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:28`

## Training length (Lorenz63 forecasting)
- **Value**: 10 time units = 400 points; test NRMSE over one Lyapunov time (1.104 in code); 10 training segments
- **Rationale**: must explore both wings of the attractor (p. 4)
- **Search range**: 160–960 points (SI Note 4 sweep)
- **Sensitivity**: error saturates around 250 points (SI Note 4)
- **Source**: paper p. 4; `LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:22`, `:26`, `:53`

## Task 2 — Double-scroll forecasting (Fig. 3)

## Time step dt (double-scroll)
- **Value**: 0.25
- **Rationale**: «To ensure a fair comparison to the Lorenz63 task» (p. 4)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 4 «we set dt = 0.25»; `DoubleScrollNVAR-RK23.py:27`

## Delay taps and feature set (double-scroll)
- **Value**: d = 3, k = 2, s = 1; 6 linear + 56 cubic monomials, no constant = 62 components (Eq. 10)
- **Rationale**: respect odd symmetry and zero mean of the attractor (p. 4)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 4 «with d = 3, k = 2, and s = 1 for a total of 62 features»; `DoubleScrollNVAR-RK23.py:46-54`

## Ridge parameter α (double-scroll)
- **Value**: Not specified in paper; code uses 1×10^-3
- **Rationale**: Not specified in paper
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `DoubleScrollNVAR-RK23.py:57` (D11)

## Training length (double-scroll)
- **Value**: 100 time units = 400 points; Lyapunov time 7.81 (code 7.8125); 10 trials
- **Rationale**: keep the number of Lyapunov times in training similar to Lorenz63 (p. 4)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 4 «from 10 to 100 units»; `DoubleScrollNVAR-RK23.py:29`, `:33`, `:325`

## Task 3 — Lorenz63 inference (Fig. 4)

## Time step, taps and spacing (inference)
- **Value**: dt = 0.05, k = 4, s = 5 (x, y only)
- **Rationale**: embedding of the attractor «as informed by Takens' embedding theorem» (p. 5)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 5 «k = 4 and s = 5 with dt = 0.05»; `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:46`, `:63`, `:65`

## Feature set (inference)
- **Value**: constant + 8 linear + 36 quadratic = 45 components; W_out 1 × 45
- **Rationale**: same constant + linear + quadratic form as Eq. 9
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 6 «45 components ... (1 × 45)»; `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:67-71`

## Ridge parameter α (inference)
- **Value**: 0.05
- **Rationale**: Not specified in paper
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: Fig. 4 caption «using α = 0.05»; `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:37`

## Training / testing length (inference)
- **Value**: 20 time units = 400 training points; 45 time units testing; 10 segments 20 time units apart
- **Rationale**: Not specified in paper
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: paper p. 5–6 «only 400 points»; `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:22`, `:26`, `:48`, `:50`

## Supplementary — noise-driven Lorenz63 (SI Note 5)

## Ridge parameter α (noise)
- **Value**: 1.4×10^-2
- **Rationale**: «To obtain good generalization, we find that we need to increase the ridge parameter»
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: SI p. 9; `LorenzConstLinQuadraticNVAR-Noise.py:57`

## Noise amplitude and seed
- **Value**: Gaussian, rms 1 per variable, sampled every dt and linearly interpolated; seed 1
- **Rationale**: «about 12% of the typical root-mean-square values of each variable» (SI p. 9)
- **Search range**: single level
- **Sensitivity**: Not specified in paper
- **Source**: SI p. 9; `LorenzConstLinQuadraticNVAR-Noise.py:64-74`
