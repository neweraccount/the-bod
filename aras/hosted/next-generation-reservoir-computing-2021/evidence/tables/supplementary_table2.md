# Supplementary Table 2: Estimated speed up of the NG-RC for the double-scroll forecasting task
- **Source**: Supplementary Table 2, Supplementary Note 3, SI p. 8
- **Caption**: "Supplementary Table 2: Estimated speed up of the NG-RC for the double-scroll forecasting task"
- **Screenshot**: supplementary_table2.png
- **Table type**: raw_table
- **Extraction method**: exact_from_text (text layer of the SI PDF, checked against the screenshot)
- **Reading confidence**: high

## Values (as printed)
| | M_warmup | M_train | N_nonlinear | N_total | N | σ_r | speed up |
|---|---|---|---|---|---|---|---|
| NG-RC | 2 | 400 | 56 | 62 | - | - | - |
| Ref. 12 | 1,000 | 1,000 | - | - | 100 | 0.01-0.05 | 8-41 |

Ref. 12 = Griffith, Pomerance & Gauthier 2019.

## ARA recomputation (not in the paper)
With the Supplementary Note 3 formula, N_total = 100 for Ref. 12 (as in Supplementary Table 1; the cell is "-" here, D09) and NG-RC cost 400·62² = 1,537,600: speed-up ≈6.6–7.2 for σ_r 0.01–0.05. The printed range «8-41» (main text: «a more modest factor of 8–41») is not reproduced (D08).

## Notes
- The SI calls the double-scroll NG-RC output layer «cubic», which matches Eq. 10.
- **Supports**: C06
