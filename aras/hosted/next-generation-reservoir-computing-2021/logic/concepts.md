# Concepts

## Reservoir computer (RC)
- **Notation**: $\mathbf r_{i+1} = (1-\gamma)\mathbf r_i + \gamma f(\mathbf A\mathbf r_i + \mathbf W\mathbf X_i + \mathbf b)$ (Eq. 1); $\mathbf Y_{i+1} = \mathbf W_{out}\mathbb O_{total,i+1}$ (Eq. 2)
- **Definition**: A recurrent network of N nodes with random, fixed adjacency matrix A and input matrix W, node decay rate γ, activation f and bias b; only the output weights W_out are trained, by regularised least squares. The standard choice is f = tanh with a linear feature vector $\mathbb O_{total} = \mathbf r$.
- **Boundary conditions**: Needs a warm-up long enough that the reservoir state forgets its initial condition; performance depends on the random draw and on several metaparameters (paper p. 2).
- **Related concepts**: Next generation reservoir computer (NG-RC), Nonlinear vector autoregression (NVAR), Tikhonov regularisation, Metaparameters

## Linear reservoir with nonlinear readout
- **Notation**: $f(r) = r$; $\mathbb O_{total} = \mathbf r \oplus (\mathbf r \odot \mathbf r)$ (Eq. 4)
- **Definition**: An RC whose nodes are linear and whose nonlinearity is moved into the feature vector, e.g. by appending the Hadamard squares of the node values. The paper cites it as «an equivalently powerful universal approximator16» with «comparable performance to the standard RC18».
- **Boundary conditions**: Universal approximation holds under the weak assumption of bounded orbits (ref. 16). The Hadamard-only readout omits mixed terms r_i r_j; the review response says the NG-RC's full set of unique monomials is the equivalent of that Hadamard readout (Peer Review File p. 11).
- **Related concepts**: Reservoir computer (RC), Nonlinear vector autoregression (NVAR)

## Nonlinear vector autoregression (NVAR)
- **Notation**: $\mathbf X_{i+1} = \mathbf W_{out}\,\mathbb O_{total,i}$ with $\mathbb O_{total}$ built from delayed inputs
- **Definition**: A regression model whose features are time-delayed observations of the input and nonlinear functions of them, with a linear output layer. Per ref. 18 it is mathematically identical to a linear-node RC with a polynomial readout: every NVAR implicitly defines an RC's connectivity matrix and parameters, and every linear polynomial-readout RC can be written as an NVAR (p. 4).
- **Boundary conditions**: The equivalence is imported from ref. 18, not re-proved here; it concerns linear-node RCs with polynomial readouts.
- **Related concepts**: Next generation reservoir computer (NG-RC), Linear reservoir with nonlinear readout, Volterra series

## Next generation reservoir computer (NG-RC)
- **Notation**: $\mathbb O_{total} = c \oplus \mathbb O_{lin} \oplus \mathbb O_{nonlin}$; $\mathbf W_{out}$ from Eq. 3
- **Definition**: The paper's name for an NVAR used as an RC: a feature vector made directly from discretely sampled input data — constant c, linear part $\mathbb O_{lin}$ (k delay taps with spacing s) and nonlinear part $\mathbb O_{nonlin}$ (unique polynomial monomials of $\mathbb O_{lin}$) — with W_out trained by Tikhonov regularisation, and «no need for a neural network» (p. 3).
- **Boundary conditions**: Demonstrated on low-dimensional, noise-free simulated systems; the feature count grows combinatorially with polynomial order and d·k.
- **Related concepts**: Linear feature vector, Nonlinear feature vector, Warm-up period, One-step increment (Euler-like) target

## Linear feature vector
- **Notation**: $\mathbb O_{lin,i} = \mathbf X_i \oplus \mathbf X_{i-s} \oplus \mathbf X_{i-2s} \oplus \dots \oplus \mathbf X_{i-(k-1)s}$ (Eq. 5)
- **Definition**: The concatenation of the d-dimensional input at the current step and k−1 previous steps spaced by s, where (s−1) is the number of skipped steps; it has d·k components. For driven systems or systems with adjustable parameters, the drive signal or parameters are also included (p. 3).
- **Boundary conditions**: Theory (refs 16, 20) calls for k → ∞; in practice the paper truncates to small k (2 for forecasting, 4 for inference).
- **Related concepts**: Time-delay tap spacing (s), Warm-up period, Takens embedding

## Nonlinear feature vector
- **Notation**: $\mathbb O^{(p)}_{nonlinear} = \mathbb O_{lin} \lceil\otimes\rceil \mathbb O_{lin} \lceil\otimes\rceil \dots \lceil\otimes\rceil \mathbb O_{lin}$ (Eq. 6, $\mathbb O_{lin}$ appearing p times)
- **Definition**: The unique monomials of order p of the linear features, collected by the operator ⌈⊗⌉ from the upper-triangular elements of the outer-product tensor. For p = 2 there are (dk)(dk+1)/2 monomials; for p = 3, (dk)(dk+1)(dk+2)/6.
- **Boundary conditions**: The paper finds «low-order polynomials are enough to obtain high performance» for its examples; higher orders become expensive (kernel trick suggested, not used).
- **Related concepts**: Volterra series, Next generation reservoir computer (NG-RC)

## Total feature vector
- **Notation**: Lorenz63 forecasting: $\mathbb O_{total} = c \oplus \mathbb O_{lin} \oplus \mathbb O^{(2)}_{nonlinear}$ (Eq. 9), $1 + dk + (dk)(dk+1)/2$ components; double-scroll: $\mathbb O_{total} = \mathbb O_{lin} \oplus \mathbb O^{(3)}_{nonlinear}$ (Eq. 10), $dk + (dk)(dk+1)(dk+2)/6$ components
- **Definition**: The full regressor vector fed to W_out; with d = 3, k = 2 it has 28 (Eq. 9) or 62 (Eq. 10) components, and 45 in the inference task (constant + 8 linear + 36 quadratic of x, y taps).
- **Boundary conditions**: Eq. 10 drops the constant and even-order terms to respect odd symmetry and zero mean of the double-scroll attractor.
- **Related concepts**: Linear feature vector, Nonlinear feature vector

## Tikhonov (ridge) regularisation
- **Notation**: $\mathbf W_{out} = \mathbf Y_d \mathbb O_{total}^T(\mathbb O_{total}\mathbb O_{total}^T + \alpha \mathbf I)^{-1}$ (Eq. 3)
- **Definition**: Regularised linear least squares for the output weights; α (the ridge parameter) «is set to prevent overfitting to the training data» and, per the paper, makes the method noise-tolerant.
- **Boundary conditions**: α values used: 2.5×10^-6 (Lorenz63 forecasting), 0.05 (inference), 1.4×10^-2 (noise-driven Lorenz63); not stated in the paper for the double-scroll task (code: 1×10^-3). The code uses `np.linalg.pinv` for the inverse.
- **Related concepts**: Reservoir computer (RC), Metaparameters

## One-step increment (Euler-like) target
- **Notation**: $\mathbf X_{i+1} = \mathbf X_i + \mathbf W_{out}\,\mathbb O_{total,i}$ (Eq. 11)
- **Definition**: For forecasting, the NG-RC is trained on the difference between the next and current state rather than the next state itself, «a simple Euler-like integration step as a lowest-order approximation to a forecasting step» so the regression focuses on the subtle part of the flow (p. 4).
- **Boundary conditions**: Used for both forecasting tasks; not used for inference (which regresses z directly).
- **Related concepts**: Flow vs vector field, Next generation reservoir computer (NG-RC)

## Flow vs vector field
- **Notation**: vector field = right-hand side of Eq. 7 / Eq. 8; flow = the map X(t) → X(t + dt)
- **Definition**: The vector field is the right-hand side of the differential equations; the flow is the one-step-ahead mapping between times. The paper states that the NG-RC «learns the flow», and that its weights differ from the vector-field coefficients (SI Note 2; Discussion).
- **Boundary conditions**: Shown for Lorenz63 only.
- **Related concepts**: One-step increment (Euler-like) target, Volterra series

## Warm-up period
- **Notation**: s·k time steps (NG-RC); M_warmup (Supplementary Tables 1–2)
- **Definition**: The number of input samples consumed before the first usable output. For the NG-RC it is the (sk) samples needed to build the first feature vector (2 for s = 1, k = 2); for a traditional RC it is the transient needed for the reservoir to forget its initial state (upwards of 10^3 to 10^5 points per refs 12, 14).
- **Boundary conditions**: The traditional-RC figure depends on its metaparameters (spectral radius, leak rate), as acknowledged in review.
- **Related concepts**: Linear feature vector, Reservoir computer (RC)

## Lyapunov time
- **Notation**: 1.1 time units (Lorenz63), 7.81 time units (double-scroll)
- **Definition**: The divergence time scale of a chaotic system; used to set forecast-error windows (NRMSE over one Lyapunov time) and to scale training durations. The code uses 1.104 and 7.8125 (the latter from a Lyapunov exponent of 0.128 per the code comment).
- **Boundary conditions**: Values are given without derivation in the paper.
- **Related concepts**: Normalised root-mean-square error (NRMSE)

## Normalised root-mean-square error (NRMSE)
- **Notation**: code: $\sqrt{\mathrm{mean}((X_{true}-X_{pred})^2)/\sigma^2_{total}}$
- **Definition**: The forecasting error metric reported in the figure captions, «over one Lyapunov time», as mean ± standard error of the mean over training segments. The paper does not define the normaliser; in the NRMSE scripts it is the sum of the per-variable variances (forecasting) or the standard deviation of z (inference) (see D02).
- **Boundary conditions**: Not defined in the paper text; two different normalisers appear in the forecasting scripts (D02).
- **Related concepts**: Lyapunov time

## Unstable steady state (USS)
- **Notation**: Lorenz63: $\mathbf X_{uss} = [0,0,0]^T, [\pm\sqrt{(8/3)(28-1)}, \pm\sqrt{(8/3)(28-1)}, 28-1]^T$ (SI Eq. 1); double-scroll: $[0,0,0]^T, [V_1, \pm V_1R_4/R_1, \pm V_1/R_1]^T$ (SI Eq. 3)
- **Definition**: Fixed points of the vector field that are unstable; used as a quantitative check of attractor reconstruction by comparing them with fixed points of the trained NG-RC map, measured as L2 distance in a unit-variance-scaled space (SI Note 1).
- **Boundary conditions**: The double-scroll V_1 solves the transcendental SI Eq. 2.
- **Related concepts**: Return map, Flow vs vector field

## Return map
- **Notation**: $(M_i, M_{i+1})$, successive local maxima of z
- **Definition**: For Lorenz63, the plot of each local maximum of z against the next; it summarises the long-term behaviour of z and is used to compare true and NG-RC «climate». Maxima are located on a degree-4 interpolating spline to reduce the effect of dt (SI Note 1).
- **Boundary conditions**: Lorenz63 only; computed over a 1,000-time-unit window.
- **Related concepts**: Unstable steady state (USS)

## Volterra series
- **Notation**: —
- **Definition**: A functional (polynomial) expansion that represents dynamical systems; polynomial functionals «are the basis of a Volterra representation for dynamical systems20 and hence they are a natural starting point» for the nonlinear features. Its rapid convergence in practice motivates truncating k and the polynomial order (p. 3).
- **Boundary conditions**: Convergence rate is an empirical observation, not proved in the paper.
- **Related concepts**: Nonlinear feature vector, Nonlinear vector autoregression (NVAR)

## Metaparameters
- **Notation**: NG-RC: k, s, dt, polynomial order p, α
- **Definition**: Settings not learned by the regression. The paper's argument is that the NG-RC has far fewer than a traditional RC (which adds, per the review response, leak rate, input-weight range, input connection probability, spectral radius and reservoir connectivity, plus N and the random draw).
- **Boundary conditions**: The paper does not report a sensitivity study of k, s or p.
- **Related concepts**: Reservoir computer (RC), Tikhonov (ridge) regularisation
