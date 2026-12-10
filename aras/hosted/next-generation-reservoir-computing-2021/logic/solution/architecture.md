# Architecture: traditional RC vs NG-RC (Fig. 1)

Source: Fig. 1 («A traditional RC is implicit in an NG-RC.») and the method section, pp. 2–4.
See [evidence/figures/figure1.md](../../evidence/figures/figure1.md).

## Traditional reservoir computer (top panel of Fig. 1)
- **Purpose**: forecast the next state Y_{i+1} = [x_f, y_f, z_f]_{i+1} of an observed dynamical system.
- **Input layer W**: fixed random matrix broadcasting X_i = [x_i, y_i, z_i] into the reservoir.
- **Reservoir A**: N interconnected nodes with fixed random adjacency matrix A; state update r_{i+1} = (1−γ) r_i + γ f(A r_i + W X_i + b) (Eq. 1), with decay rate γ, activation f (tanh in the standard RC) and bias b.
- **Readout W_out**: trained linear map Y_{i+1} = W_out r_{i+1} (Eq. 2 with a linear feature vector); the only trained part.
- **Interactions**: forecasting feeds Y back as the next input; the reservoir must first be warmed up.
- **Key design choices**: random matrices and metaparameters (N, γ, spectral radius of A, input scaling, sparsity, α) chosen by search.

## Equivalence bridge
- Fig. 1 labels the link between the panels «Exact equivalence RC=NVAR=NG-RC in Ref. (18)»: a linear-node RC with polynomial readout equals an NVAR (imported from ref. 18).

## Next generation reservoir computer (bottom panel of Fig. 1)
- **Purpose**: same forecast without a reservoir.
- **Linear feature block O_lin,i**: the current and previous samples [x_i, x_{i−1}, y_i, y_{i−1}, z_i, z_{i−1}] (two times shown, i.e. k = 2, s = 1) — Eq. 5.
- **Nonlinear feature block O_nonlin,i**: products of the linear features [x_i x_i, x_i x_{i−1}, x_i y_i, …, x_{i−1} x_{i−1}, x_{i−1} y_i, …, z_i z_{i−1}, z_{i−1} z_{i−1}] (quadratic functional shown) — Eq. 6; arrows in the figure fan each linear feature out to the monomials that contain it.
- **Total feature vector O_total,i**: concatenation of O_lin,i and O_nonlin,i (the figure omits the constant c used in Eq. 9).
- **Readout W_out**: trained linear map giving [x_f, y_f, z_f]_{i+1}; in the forecasting tasks it is trained on the increment (Eq. 11), which the figure does not show.
- **Interactions**: no recurrent state; each output depends only on the last (s·k) samples, which is why the warm-up is s·k samples.
- **Key design choices**: k, s, polynomial order (and which monomials to keep), constant term on/off, α.

## Variants used in the paper
| Task | Linear part | Nonlinear part | Constant | Components | Source |
|---|---|---|---|---|---|
| Lorenz63 forecasting | x, y, z at t, t−dt (k = 2, s = 1) | all 21 unique quadratic monomials | yes | 28 | Eq. 9; p. 4 |
| Double-scroll forecasting | V1, V2, I at t, t−dt (k = 2, s = 1) | all 56 unique cubic monomials | no | 62 | Eq. 10; p. 4 |
| Lorenz63 inference of z | x, y at t, t−5dt, t−10dt, t−15dt (k = 4, s = 5) | all 36 unique quadratic monomials | yes | 45 | p. 5–6; repo `LorenzPredictZQuadraticNVARtimedelayNRMSE-RK23.py:63-71` |

The component counts follow the formulas [1 + dk + (dk)(dk+1)/2] (Eq. 9) and [dk + (dk)(dk+1)(dk+2)/6] (Eq. 10): for d = 3, k = 2, 1 + 6 + 21 = 28 and 6 + 56 = 62; for the inference task with 2 observed variables and k = 4, 1 + 8 + 36 = 45. The N_nonlinear entries of Supplementary Tables 1–2 (21, 56) match.
