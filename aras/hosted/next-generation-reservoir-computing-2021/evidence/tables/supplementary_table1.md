# Supplementary Table 1: Estimated speed up of the NG-RC for the Lorenz63 forecasting task
- **Source**: Supplementary Table 1, Supplementary Note 3, SI p. 8
- **Caption**: "Supplementary Table 1: Estimated speed up of the NG-RC for the Lorenz63 forecasting task"
- **Screenshot**: supplementary_table1.png
- **Table type**: raw_table
- **Extraction method**: exact_from_text (text layer of the SI PDF, checked against the screenshot)
- **Reading confidence**: high

## Values (as printed)
| | M_warmup | M_train | N_nonlinear | N_total | N | σ_r | speed up |
|---|---|---|---|---|---|---|---|
| NG-RC | 2 | 400 | 21 | 28 | - | - | - |
| Ref. 12 | 1,000 | 1,000 | - | 100 | 100 | 0.01-0.05 | 33-163 |
| Ref. 3 | ? (set to 0) | 5,000 | - | 300 | 300 | 0.02 | 1.5×10^3 |
| Ref. 14 | 10^5 | 6×10^4 | | 4,000 | 2,000 | 0.02 | 3.2×10^6 |

Ref. 12 = Griffith, Pomerance & Gauthier 2019 (RW in logic/related_work.md); Ref. 3 = Pathak et al. 2017; Ref. 14 = Lu, Hunt & Ott 2018. The Ref. 14 N_nonlinear cell is blank in the PDF.

## How the speed-up is defined (Supplementary Note 3)
«We estimate the speed up by summing the dominant contributions for the traditional RC and divide by the sum for the NG-RC.» NG-RC: ridge regression O(M_train N_total²). Traditional RC: O(σ_r (M_warmup+M_train) N_total²) for the reservoir update plus O(M_train N_total²) for ridge regression. Special-function (tanh) evaluations are counted but «do not use it in comparing the computational complexity».

## ARA recomputation (not in the paper)
Using the formula above with the printed cells (NG-RC cost 400·28² = 313,600):
| Row | Recomputed speed-up | Printed |
|---|---|---|
| Ref. 3 (σ_r 0.02, M_warmup 0) | ≈1,464 | 1.5×10^3 (agrees) |
| Ref. 14 | ≈3.22×10^6 | 3.2×10^6 (agrees) |
| Ref. 12 (σ_r 0.01–0.05) | ≈32.5–35.1 | 33-163 (lower end agrees; upper end not reproduced) |

The main text gives «~33–162» for the same range (D06). If Ref. 12 used M_train = 10,000 (the Peer Review File says «In our own work in Ref. 9, we use 10,000 data points», in review-stage numbering; *ARA interpretation*: probably published ref. 12), the range becomes ≈322–336, so 163 is not reproduced either way (D08).

## Notes
- The SI calls the Lorenz63 NG-RC output layer «quartic»; the paper's Lorenz63 feature vector is quadratic (D07).
- *ARA interpretation*: the NG-RC row's M_warmup = 2 equals s·k = 1·2 (C05).
- **Supports**: C04, C05, C06
