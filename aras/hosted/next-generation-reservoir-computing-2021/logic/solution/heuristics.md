# Heuristics

Practical rules the paper (or its Supplementary Information) states. There is no `src/execution/`
directory (the code persists in the pinned repository), so `Code ref` points to the GitHub file at
the pinned commit.

## H01: Learn the one-step increment, not the next state
- **Rationale**: «To allow the NG-RC to focus on the subtle details of this process, we use a simple Euler-like integration step as a lowest-order approximation to a forecasting step by modifying Eq. 2 so that the NG-RC learns the difference between the current and future step» (p. 4).
- **Sensitivity**: Not specified in paper (no ablation without the increment).
- **Bounds**: Used for forecasting only; the inference task regresses the variable directly.
- **Code ref**: [LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:142](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py#L142)
- **Source**: Eq. 11, p. 4

## H02: Keep k small and use low-order polynomials
- **Rationale**: Theory asks for k → ∞, but «the Volterra series converges rapidly, and hence truncating k to small values does not incur large error»; multistep integrators need only a few sub-steps (p. 3). «We find that low-order polynomials are enough to obtain high performance» (p. 3).
- **Sensitivity**: Not specified in paper.
- **Bounds**: k = 2 (forecasting), k = 4 (inference); quadratic or cubic. The review response adds that quadratic or cubic sufficed «for all examples given in the manuscript and in several other systems we have studied recently but have not yet published» (Peer Review File p. 7).
- **Code ref**: [LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:71](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py#L71)
- **Source**: paragraph after Eq. 5 and before Eq. 6, p. 3

## H03: Match the feature set to the attractor's symmetry
- **Rationale**: For the double-scroll system «the attractor has odd symmetry and has zero mean for all variables ... To respect these characteristics» the constant and even-order terms are dropped (Eq. 10), which also makes the zero USS exact (SI p. 2).
- **Sensitivity**: Not specified in paper.
- **Bounds**: Applies to odd-symmetric, zero-mean attractors.
- **Code ref**: [DoubleScrollNVAR-RK23.py:52-54](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/DoubleScrollNVAR-RK23.py#L52-L54)
- **Source**: Eq. 10, p. 4; Supplementary Note 1

## H04: Make the training set cover the attractor, scaled by the Lyapunov time
- **Rationale**: «The set needs to be long enough for the phase-space trajectory to explore both wings of the strange attractor» (p. 4); for the slower double-scroll system the training time is extended «from 10 to 100 units to keep the number of Lyapunov times covered during training similar» (p. 4).
- **Sensitivity**: Error is larger and more α-sensitive for small training sets (SI Note 4).
- **Bounds**: ≈250 points saturates the Lorenz63 NRMSE at dt = 0.025 (SI Note 4); 400 points used throughout.
- **Code ref**: [DoubleScrollNVAR-RK23.py:29](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/DoubleScrollNVAR-RK23.py#L29)
- **Source**: Results p. 4; Supplementary Note 4

## H05: Choose dt to give a few tens of samples per Lyapunov time
- **Rationale**: «If dt is too small, only a small region of the attractor is visited for a small number of data points. If dt is too large, higher-order nonlinear features might be needed. Our choice of dt, which gives about 40 points per Lyapunov time, balances these two constraints» (SI Note 4). The review response gives a different account (D15).
- **Sensitivity**: Not quantified.
- **Bounds**: dt = 0.025 (Lorenz63, ≈44 points per Lyapunov time), 0.25 (double-scroll, ≈31), 0.05 (inference, ≈22).
- **Code ref**: [LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py:51](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVARtimedelayNRMSE-RK23.py#L51)
- **Source**: Supplementary Note 4, SI pp. 8–9

## H06: Use skipped delay taps (s > 1) for inference, guided by embedding
- **Rationale**: «we use k = 4 and s = 5 with dt = 0.05 to generate an embedding of the full attractor to infer the other component, as informed by Takens' embedding theorem29» (p. 5). The review response says the chosen delay «is consistent with expectations if we were performing an embedding (such as optimizing the mutual information)» (Peer Review File p. 5).
- **Sensitivity**: Not specified in paper.
- **Bounds**: Total look-back (k−1)·s·dt = 0.75 time units in the paper's setting (*ARA interpretation*: 3 × 5 × 0.05).
- **Code ref**: [LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:63-65](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py#L63-L65)
- **Source**: Results p. 5

## H07: Increase the ridge parameter when the data are noisy
- **Rationale**: «To obtain good generalization, we find that we need to increase the ridge parameter to α = 1.4×10-2» (SI Note 5); «the NG-RC learns the equivalent noise-free system as long as α is increased demonstrating the importance of regularization» (Discussion).
- **Sensitivity**: Not specified in paper (no α sweep reported).
- **Bounds**: α = 2.5×10^-6 noise-free vs 1.4×10^-2 with rms-1 noise (Lorenz63).
- **Code ref**: [LorenzConstLinQuadraticNVAR-Noise.py:57](https://github.com/quantinfo/ng-rc-paper-code/blob/8516a6ba47eb627212437e3d842c76074fd68399/LorenzConstLinQuadraticNVAR-Noise.py#L57)
- **Source**: Supplementary Note 5; Discussion p. 6
