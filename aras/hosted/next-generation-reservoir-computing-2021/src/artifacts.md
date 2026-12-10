# Code Artifacts (pointer index)

Repository: `quantinfo/ng-rc-paper-code`, pinned commit `8516a6ba47eb627212437e3d842c76074fd68399`
(15 tracked files; all listed below). Base URL:
`https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/`.
Every script is standalone (no shared module); each re-implements the NVAR feature construction.
Run any of them with `python <script>.py`.

## Lorenz63 forecasting — figure script
- **File(s) in repo**: [LorenzConstLinQuadraticNVARtimedelay-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVARtimedelay-RK23.py) (249 lines)
- **Nature**: experiment script
- **What it does / contains**: Integrates Lorenz63 (RK23, dt = 0.025), trains the 28-feature NG-RC on 10 time units (α = 2.5×10^-6), forecasts 120 time units, prints training/test NRMSE for this single segment and draws Fig. 2 (`predict-lorenz.*`). Forecast loop leaves the constant feature at 0 (D01); NRMSE uses pooled variance (D02).
- **How to use / run**: `python LorenzConstLinQuadraticNVARtimedelay-RK23.py`
- **Claims supported**: C01, C02

## Lorenz63 forecasting — NRMSE and fixed points
- **File(s) in repo**: [LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py) (251 lines)
- **Nature**: experiment script
- **What it does / contains**: 10 training segments (offsets 5–95 time units); mean ± standard error of training NRMSE and one-Lyapunov-time test NRMSE; NG-RC fixed points via `fsolve` and their normalised distances to the true USSs (Fig. 2 caption values, SI Note 1).
- **How to use / run**: `python LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py` (prints summaries)
- **Claims supported**: C01, C02, C05

## Lorenz63 return map
- **File(s) in repo**: [LorenzConstLinQuadraticNVARtimedelayReturnMap-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVARtimedelayReturnMap-RK23.py) (227 lines)
- **Nature**: experiment script
- **What it does / contains**: Trains the Lorenz63 NG-RC, free-runs it for 1,000 time units, finds z maxima on a degree-4 spline and plots the return map against true Lorenz63 (Supplementary Figure 1, `lorenz-rmap.*`).
- **How to use / run**: `python LorenzConstLinQuadraticNVARtimedelayReturnMap-RK23.py`
- **Claims supported**: C02

## Lorenz63 training-set-size sweep
- **File(s) in repo**: [LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py) (206 lines)
- **Nature**: experiment script
- **What it does / contains**: 21 training lengths (4–24 time units), 20 segments each; plots test NRMSE vs training-set size (Supplementary Figure 5, `NRMSEvsTrainingPoints.*`).
- **How to use / run**: `python LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py`
- **Claims supported**: C03, C04, C12

## Lorenz63 output weights (forecasting)
- **File(s) in repo**: [LorenzQuadraticNVARtimedelayWout-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzQuadraticNVARtimedelayWout-RK23.py) (226 lines)
- **Nature**: experiment / plotting script
- **What it does / contains**: Trains W_out (switch `cte` for the constant term; 1 by default) and draws bar charts coloured by presence in the vector field (Supplementary Figures 2–3, `predict-lorenz-wout*.`).
- **How to use / run**: `python LorenzQuadraticNVARtimedelayWout-RK23.py`
- **Claims supported**: C08

## Lorenz63 forecasting with noise
- **File(s) in repo**: [LorenzConstLinQuadraticNVAR-Noise.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVAR-Noise.py) (284 lines)
- **Nature**: experiment script
- **What it does / contains**: Adds Gaussian noise (rms 1, seed 1, linearly interpolated) to the Lorenz63 right-hand sides, trains with α = 1.4×10^-2, forecasts and compares with a trajectory integrated from the last training state (integrated with the noisy RHS, D04); the forecast loop leaves the constant feature at 0 (`:152`) and the reported error is computed from that forecast (`:180`) (D01); draws Supplementary Figure 6 (`predict-lorenz-noisy.*`).
- **How to use / run**: `python LorenzConstLinQuadraticNVAR-Noise.py`
- **Claims supported**: C10

## Double-scroll forecasting, NRMSE and fixed points
- **File(s) in repo**: [DoubleScrollNVAR-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/DoubleScrollNVAR-RK23.py) (369 lines)
- **Nature**: experiment script
- **What it does / contains**: Integrates the double-scroll circuit (RK23, dt = 0.25), trains the 62-feature odd-cubic NG-RC (α = 1×10^-3, not stated in paper), draws Fig. 3 (`predict-dscroll.*`), then runs 10 trials for NRMSE and USS distances (Fig. 3 caption, SI Note 1).
- **How to use / run**: `python DoubleScrollNVAR-RK23.py`
- **Claims supported**: C01, C02, C07, C11, C12, C13

## Lorenz63 inference — figure script
- **File(s) in repo**: [LorenzPredictZQuadraticNVARtimedelay-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzPredictZQuadraticNVARtimedelay-RK23.py) (211 lines)
- **Nature**: experiment script
- **What it does / contains**: Infers z from x, y delay features (k = 4, s = 5, dt = 0.05, α = 0.05; 45 features), prints training/testing NRMSE for one segment and draws Fig. 4 (`infer-lorenz.*`). Integrates with RK45 despite its name (D10).
- **How to use / run**: `python LorenzPredictZQuadraticNVARtimedelay-RK23.py`
- **Claims supported**: C09

## Lorenz63 inference — NRMSE and run time
- **File(s) in repo**: [LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py) (162 lines)
- **Nature**: experiment script
- **What it does / contains**: 10 segments (offsets 5–185 time units); mean ± standard error of training and testing NRMSE (normalised by std of z) and of feature-construction + regression run time (Fig. 4 caption values).
- **How to use / run**: `python LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py`
- **Claims supported**: C09, C14

## Lorenz63 inference — output weights
- **File(s) in repo**: [LorenzPredictZQuadraticNVARtimedelayWout-RK23.py](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzPredictZQuadraticNVARtimedelayWout-RK23.py) (176 lines)
- **Nature**: plotting script
- **What it does / contains**: Trains the inference W_out and plots its 45 components, full and zoomed (Supplementary Figure 4, `infer-lorenz-wout.*`).
- **How to use / run**: `python LorenzPredictZQuadraticNVARtimedelayWout-RK23.py`
- **Claims supported**: C09

## Operation-count comparison (Supplementary Note 3)
- **File(s) in repo**: none — the cost estimate of Supplementary Tables 1–2 is analytic and has no script.
- **Nature**: analysis in the SI
- **What it does / contains**: see [../logic/solution/algorithm.md](../logic/solution/algorithm.md) §6.
- **How to use / run**: n/a
- **Claims supported**: C04, C05, C06

## Environment and repository metadata
- **File(s) in repo**: [README.md](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/README.md), [requirements.txt](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/requirements.txt), [requirements-exact.txt](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/requirements-exact.txt), [LICENSE](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LICENSE), [.gitignore](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/.gitignore)
- **Nature**: configuration / documentation
- **What it does / contains**: Usage instructions and BibTeX (README); dependency minimums and the exact versions used in the paper (requirements files); MIT License; ignore rules for generated figures and the virtual environment.
- **How to use / run**: `python3 -m venv env && ./env/bin/pip install -r requirements-exact.txt`
- **Claims supported**: all (reproducibility)
