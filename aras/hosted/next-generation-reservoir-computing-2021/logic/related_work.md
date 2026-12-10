# Related Work

Reference numbers are the paper's. DOIs as printed in the reference list (fulltext.xml); "Not
given" where the list has none.

## RW01: Bollt, 2021 (ref. 18)
- **DOI**: 10.1063/5.0024890
- **Type**: imports
- **Delta**:
  - What changed: Ref. 18 proves that an NVAR is equivalent to a linear RC with polynomial nonlinear readout; this paper turns the equivalence into a practical design (the NG-RC) and tests it on three RC benchmarks.
  - Why: «These results are in the form of an existence proof» (p. 2); the paper shows «it is easy to design a well-performing NVAR».
- **Claims affected**: C01, C02, C05
- **Adopted elements**: RC = NVAR equivalence (Fig. 1 «Exact equivalence RC=NVAR=NG-RC in Ref. (18)»); linear reservoir with Hadamard-squared readout (Eq. 4).

## RW02: Gonon & Ortega, 2020 (ref. 16)
- **DOI**: 10.1109/TNNLS.2019.2899649
- **Type**: imports
- **Delta**:
  - What changed: Universality of RCs (nonlinear nodes + linear readout, or linear nodes + nonlinear readout) under bounded orbits; the NG-RC relies on it to justify a polynomial readout over delays.
  - Why: Provides the theoretical basis that k should be large, which the paper then truncates.
- **Claims affected**: C01
- **Adopted elements**: universal-approximator argument; bounded-orbit assumption.

## RW03: Hart, Hook & Dawes, 2021 (ref. 17)
- **DOI**: 10.1016/j.physd.2021.132882
- **Type**: imports
- **Delta**:
  - What changed: Shows echo state networks trained by Tikhonov least squares are L2(μ) approximators of ergodic dynamical systems; cited with ref. 16 for the equivalent power of nonlinear-readout RCs.
  - Why: Theoretical support for training only the readout with Tikhonov regularisation.
- **Claims affected**: C01
- **Adopted elements**: Tikhonov-trained readout as a universal approximator.

## RW04: Franz & Schölkopf, 2006 (ref. 20)
- **DOI**: 10.1162/neco.2006.18.12.3097
- **Type**: imports
- **Delta**:
  - What changed: Unifies Wiener/Volterra theory and polynomial kernel regression; the paper uses polynomial (Volterra) functionals as its nonlinear features and mentions the kernel trick as a way to reach high orders.
  - Why: «Polynomial functionals are the basis of a Volterra representation for dynamical systems20 and hence they are a natural starting point.»
- **Claims affected**: C01, C07
- **Adopted elements**: polynomial features; kernel-trick option (not used).

## RW05: Billings, 2013 — NARX (ref. 21)
- **DOI**: Not given (book, John Wiley & Sons)
- **Type**: extends
- **Delta**:
  - What changed: The NG-RC is «most closely related to multi-input, multiple-output nonlinear autoregression with exogenous inputs (NARX)»; it adds Tikhonov regularisation, which NARX does not use, and a theoretical link to an implicit RC.
  - Why: The paper says the combination «is needed to obtain the good performance demonstrated here».
- **Claims affected**: C01, C10
- **Adopted elements**: NARX-style delayed and polynomial regressors; inclusion of drive signals and system parameters in O_lin. The NARX forward term-selection procedure is described as «tedious» and not adopted.

## RW06: Griffith, Pomerance & Gauthier, 2019 (ref. 12)
- **DOI**: 10.1063/1.5120710
- **Type**: baseline
- **Delta**:
  - What changed: Low-connectivity traditional RC (N = 100) for Lorenz63 and double-scroll forecasting, optimised by Bayesian optimisation; the NG-RC replaces it with an explicit feature vector of 28 or 62 components.
  - Why: Used as the «typical already efficient traditional RC» in the cost comparison.
- **Claims affected**: C01, C05, C06
- **Adopted elements**: Same benchmark systems; literature parameters for Supplementary Tables 1–2.

## RW07: Pathak, Lu, Hunt, Girvan & Ott, 2017 (ref. 3)
- **DOI**: 10.1063/1.5010300
- **Type**: baseline
- **Delta**:
  - What changed: Traditional RC (N = 300) replicating chaotic attractors and Lyapunov exponents; the NG-RC claims comparable forecasting with far fewer features.
  - Why: Literature reference point for Lorenz63 forecasting quality and cost.
- **Claims affected**: C01, C06
- **Adopted elements**: Supplementary Table 1 row «Ref. 3».

## RW08: Lu, Hunt & Ott, 2018 (ref. 14)
- **DOI**: 10.1063/1.5039508
- **Type**: baseline
- **Delta**:
  - What changed: High-accuracy traditional RC for attractor reconstruction (N = 2,000, N_total = 4,000, 6×10^4 training and 10^5 warm-up steps); also the source of the «climate» terminology and the generalized-synchronization argument.
  - Why: Upper reference point for the cost comparison (3.2×10^6) and the warm-up comparison.
- **Claims affected**: C02, C04, C05, C06
- **Adopted elements**: «climate» notion (reconstructing the attractor); Supplementary Table 1 row «Ref. 14».

## RW09: Pyle et al., 2021 (ref. 30)
- **DOI**: 10.1098/rsta.2020.0246
- **Type**: extends
- **Delta**:
  - What changed: Found «good performance with a simplified NG-RC but without the theoretical framework and justification presented here»; also forecast a multi-scale spatiotemporal system with a similar approach.
  - Why: Independent evidence that NVAR-like models work, including beyond low-dimensional systems.
- **Claims affected**: C01
- **Adopted elements**: none directly; cited as supporting evidence.

## RW10: Crutchfield & McNamara, 1987 (ref. 25)
- **DOI**: Not given (Complex Systems 1, 417–452)
- **Type**: bounds
- **Delta**:
  - What changed: Least-squares recovery of equations of motion (the vector field) from data; the NG-RC instead learns the flow over a finite step.
  - Why: Contrast between vector-field identification and flow learning.
- **Claims affected**: C08
- **Adopted elements**: none

## RW11: Brunton, Proctor, Kutz & Bialek, 2016 — SINDy (ref. 27)
- **DOI**: 10.1073/pnas.1517384113
- **Type**: bounds
- **Delta**:
  - What changed: Sparse (LASSO-type) identification of governing equations, i.e. the vector field; the NG-RC uses dense ridge regression on the one-step flow.
  - Why: Shows the NG-RC's goal differs; LASSO also named as a possible way to prune small W_out components.
- **Claims affected**: C08
- **Adopted elements**: none (pruning left to future work)

## RW12: Almomani, Sun & Bollt, 2020 (ref. 32)
- **DOI**: 10.1063/1.5133386
- **Type**: bounds
- **Delta**:
  - What changed: Entropic (information-theoretic) regression for nonlinear system identification; cited as another vector-field-modelling method and a possible feature-selection tool.
  - Why: Contrast and future pruning option.
- **Claims affected**: C08
- **Adopted elements**: none

## RW13: Vogel, 2002 — Tikhonov regularisation (ref. 6)
- **DOI**: Not given (SIAM book)
- **Type**: imports
- **Delta**:
  - What changed: Standard regularised least-squares (Eq. 3) used unchanged to fit W_out.
  - Why: Prevents overfitting and gives noise tolerance (C10).
- **Claims affected**: C01, C10
- **Adopted elements**: Tikhonov regularisation with ridge parameter α.

## RW14: Lorenz, 1963 (ref. 23)
- **DOI**: 10.1175/1520-0469(1963)020<0130:DNF>2.0.CO;2
- **Type**: imports
- **Delta**:
  - What changed: Source of the Lorenz63 benchmark system (Eq. 7).
  - Why: Standard chaotic test system.
- **Claims affected**: C01, C02, C03, C08, C09, C10
- **Adopted elements**: Eq. 7 with σ = 10, ρ = 28, β = 8/3.

## RW15: Chang, Bienfang, Hall, Gardner & Gauthier, 1998 (ref. 24)
- **DOI**: 10.1063/1.166357 (Chaos 8, 782–790)
- **Type**: imports
- **Delta**:
  - What changed: Source of the double-scroll electronic circuit model (Eq. 8).
  - Why: Its vector field is not polynomial (sinh), testing polynomial features on a non-polynomial system.
- **Claims affected**: C01, C07
- **Adopted elements**: Eq. 8 in dimensionless form.

## RW16: Takens, 1981 (ref. 29)
- **DOI**: Not given (in Dynamical Systems and Turbulence, Warwick 1980, Springer, 1981)
- **Type**: imports
- **Delta**:
  - What changed: Delay-embedding theorem motivating k = 4, s = 5 for the inference task.
  - Why: To «generate an embedding of the full attractor to infer the other component».
- **Claims affected**: C09
- **Adopted elements**: time-delay embedding with skipped taps.

## Brief entries (remaining citation footprint)
- Ref. 1 — Jaeger & Haas 2004, Science (10.1126/science.1091277): origin of reservoir computing (echo state networks); background.
- Ref. 2 — Maass, Natschläger & Markram 2002, Neural Comput. (10.1162/089976602760407955): liquid state machines; background.
- Ref. 4 — Pathak et al. 2018, PRL (10.1103/PhysRevLett.120.024102): RC on large spatiotemporal chaos; cited for high-dimensional forecasting and for parallel-reservoir scaling (review file).
- Ref. 5 — Bengio, Boulanger-Lewandowski & Pascanu 2013, ICASSP (10.1109/ICASSP.2013.6639349): vanishing-gradient problem that random fixed reservoirs avoid.
- Ref. 7 — Vlachas et al. 2020, Neural Netw. (10.1016/j.neunet.2020.02.016): RC vs backpropagation RNNs; RCs need smaller data and train faster.
- Ref. 8 — Bompas, Georgeot & Guéry-Odelin 2020, Chaos (10.1063/5.0021264): accuracy of neural networks for chaotic dynamics; same point as ref. 7.
- Ref. 9 — Yperman & Becker 2016, arXiv:1611.0519: Bayesian hyperparameter optimisation for RCs (metaparameter cost).
- Ref. 10 — Livi, Bianchi & Alippi 2018, IEEE TNNLS (10.1109/TNNLS.2016.2644268): edge-of-criticality via Fisher information (metaparameter selection).
- Ref. 11 — Thiede & Parlitz 2019, Neural Netw. (10.1016/j.neunet.2019.02.001): gradient-based hyperparameter optimisation in ESNs.
- Ref. 13 — Antonik et al. 2021, Cogn. Comput.: Bayesian optimisation of photonic RCs (added after review).
- Ref. 15 — Platt et al. 2021, arXiv:2103.0036: generalized synchronization for robust RC forecasting.
- Ref. 19 — Gauthier 2018, SIAM News: continuous-time / delay reservoirs.
- Ref. 22 — Kim et al. 2021, Nat. Mach. Intell. (10.1038/s42256-021-00321-2): including accessible system parameters as inputs.
- Ref. 26 — Wang, Lai, Grebogi & Ye 2011, PRX: compressive-sensing network reconstruction (sparse vector-field methods).
- Ref. 28 — Lai 2021, Chaos: sparse optimisation for finding system equations.
- Ref. 31 — Carleman 1932, Acta Math. (10.1007/BF02546499): data-driven linearisation (Carleman embedding) background.
- Ref. 33 — Grieves 2019: digital twins (application outlook).
- Ref. 34 — Wikner et al. 2020, Chaos (10.1063/5.0005541): hybrid ML + knowledge-based forecasting (application outlook).
- Ref. 35 — Wikner et al. 2021, Chaos (10.1063/5.0048050): data assimilation with hybrid forecasting (application outlook).
- Ref. 36 — Canaday, Pomerance & Gauthier 2021, J. Phys. Complex. (10.1088/2632-072X/ac24f3): model-free control with RCs (application outlook).
- Ref. 37 — Li et al. 2020, arXiv:2010.08895 (ICLR 2021): Fourier neural operator; speeding up turbulence simulation (application outlook).
- Ref. 38 — Gauthier, Griffith & de sa Barbosa 2021 (10.5281/zenodo.5218954): the code repository indexed in [src/artifacts.md](../src/artifacts.md).
