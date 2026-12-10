# Problem Specification

## Observations

### O1: Traditional RCs depend on random matrices with no selection guidance
- **Statement**: In a traditional RC the input matrix W and reservoir adjacency matrix A are drawn at random and fixed; the paper states «Using random matrices in an RC presents problems: many perform well, but others do not all and there is little guidance to select good or bad matrices.»
- **Evidence**: Introduction, p. 2 (fulltext.xml, Introduction paragraph 3). The peer-review response (Peer Review File, p. 9) adds that among «100 different optimized realizations, we always find some outliers that perform >10x worse that the median performer due only to the different random topologies» — an author statement in the review file, not a result in the paper.
- **Implication**: Performance of a traditional RC is a distribution over random draws; a design with no random matrices removes that variance.

### O2: Traditional RCs carry many metaparameters that need costly optimisation
- **Statement**: «there are several RC metaparameters that can greatly affect its performance and require optimization9–13» and «there are no known design rules for obtaining generalized synchronization».
- **Evidence**: Introduction, p. 2. The review response (Peer Review File, p. 9) lists the five metaparameters the authors optimised in ref. 12 (node leak rate, input-weight range, input connection probability, spectral radius, reservoir connectivity) plus the ridge parameter.
- **Implication**: The cost of using an RC is dominated by metaparameter search, not by a single training run.

### O3: A linear reservoir with a nonlinear readout is an equally powerful universal approximator, and is identical to an NVAR
- **Statement**: «an RC with linear activation nodes combined with a feature vector that is a weighted sum of nonlinear functions of the reservoir node values is an equivalently powerful universal approximator16,17. Furthermore, such an RC is mathematically identical to a nonlinear vector autoregression (NVAR) machine18.»
- **Evidence**: Introduction, p. 2; Eq. 4 and the paragraph after Eq. 6, pp. 3–4; Fig. 1 («Exact equivalence RC=NVAR=NG-RC in Ref. (18)»). This is an imported result (refs 16–18), not proved in this paper.
- **Implication**: The recurrent network can be dropped and its effect represented by time-delay taps and polynomial features.

### O4: Traditional RCs need long warm-up transients
- **Statement**: «A typical warm-up time in traditional RC for the same task can be upwards of 103 to 105 data points12,14» (i.e. 10^3 to 10^5).
- **Evidence**: paragraph after Eq. 5, p. 3; Supplementary Table 1 (M_warmup = 1,000 for ref. 12 and 10^5 for ref. 14).
- **Implication**: Data that only serve to wash out the reservoir's initial condition are wasted in data-poor settings.

### O5: Prior data-driven model-discovery methods target the vector field, not the flow
- **Statement**: Data-driven linearisation methods «represent the vector field by projecting onto a finite linear subspace spanned by simple functions, usually monomials ... The goal of these methods is to model the vector field from data, as opposed to the NG-RC developed here that forecasts over finite time steps and thus learns the flow of the dynamical system.»
- **Evidence**: Discussion, p. 6 (refs 25–28, 31, 32).
- **Implication**: A one-step forecaster need not recover the ODE right-hand side; its weights can differ from the vector field (see C08).

## Gaps

### G1: No design rules for a well-performing RC
- **Statement**: Choosing good random matrices and metaparameters for an RC has no known recipe; the generalized-synchronization criterion is suggestive only.
- **Caused by**: O1, O2
- **Existing attempts**: Bayesian optimisation (refs 9, 12, 13), Fisher-information criticality (ref. 10), gradient-based hyperparameter optimisation (ref. 11), generalized-synchronization tests (refs 14, 15).
- **Why they fail**: They search a high-dimensional metaparameter space at substantial compute cost and still leave realisation-to-realisation variance (O1).

### G2: The RC = NVAR equivalence was only an existence proof
- **Statement**: «These results are in the form of an existence proof: There exists an NVAR that can perform equally well as an optimized RC». Whether a practical NVAR can be designed easily for standard RC benchmarks had not been shown.
- **Caused by**: O3
- **Existing attempts**: NARX models in system identification (ref. 21) — without Tikhonov regularisation and without an RC link; Pyle et al. (ref. 30) — a simplified NG-RC «without the theoretical framework and justification presented here».
- **Why they fail**: Per the paper, Tikhonov regularisation is not used in NARX and there is no theoretical link from NARX to an implicit RC (Discussion, p. 6).

### G3: Data hunger and long training/warm-up in ML forecasters of dynamical systems
- **Statement**: «many of these algorithms tend to be data hungry, requiring long observation times and substantial computational resources» (Introduction, p. 2), and RCs need long warm-ups (O4).
- **Caused by**: O2, O4
- **Existing attempts**: Traditional RCs already train with linear regression and smaller data than deep learning (refs 7, 8).
- **Why they fail**: The reservoir must still be simulated through warm-up and training, and its metaparameters optimised.

## Key Insight
- **Insight**: Because a linear-node RC with a polynomial readout is identical to an NVAR, one can skip the reservoir and build the feature vector directly as constant ⊕ k delay taps (spacing s) ⊕ unique low-order monomials of the taps, then train only W_out by ridge regression on the one-step increment. The truncation to small k and low polynomial order is motivated by the rapid convergence of Volterra series and by the analogy with multistep ODE integrators (paragraph after Eq. 5, p. 3).
- **Derived from**: O3, O5 (with O1, O2, O4 as the costs this removes)
- **Enables**: A forecaster with no random matrices, few metaparameters (k, s, dt, polynomial order, α), a warm-up of s·k samples and a few hundred training points (claims C01–C05, C11).

## Assumptions
- A1: The dynamical system has bounded orbits (the condition for the universal-approximation results of ref. 16, Introduction p. 2).
- A2: Data are noise-free numerical simulations (Discussion: «Our study only considers data generated by noise-free numerical simulations of models»), except the noise test of Supplementary Note 5.
- A3: The training window explores the attractor: «The set needs to be long enough for the phase-space trajectory to explore both wings of the strange attractor» (Results, p. 4).
- A4: Low-order polynomial features are enough; the paper says «We find that low-order polynomials are enough to obtain high performance» for the systems studied (p. 3).
- A5: The system is low-dimensional (Discussion: «We also only consider low-dimensional dynamical systems»).
- A6: For the forecasting tasks the full state (all d variables) is observed and fed to the NG-RC; only the inference task (C09) works from a subset of the variables (*ARA interpretation*: an implicit assumption of the forecasting setup, made explicit here; the forecasting results say nothing about partially observed systems).
- A7: Training and test segments come from the same long simulated trajectory on the same stationary attractor, with fixed system parameters (*ARA interpretation*: the scripts take training and test windows from one integration from a fixed initial condition, except that the noise script integrates its comparison trajectory separately from the last training state; no regime change or parameter drift is tested).
