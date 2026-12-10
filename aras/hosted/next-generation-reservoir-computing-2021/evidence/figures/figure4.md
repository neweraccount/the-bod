# Figure 4: Inference using an NG-RC
- **Source**: Figure 4, Results, paper p. 6
- **Caption**: "Inference using an NG-RC. a–c Lorenz63 variables during the training phase (blue) and prediction (c, red). The predictions overlay the training data in (c), resulting in a purple trace (NRMSE = 9.5 ± 0.1 × 10−3 using α = 0.05). d–f Lorenz63 variables during the testing phase, where the predictions overlay the training data in (f), resulting in a purple trace (NRMSE = 1.75 ± 0.3 × 10−2)."
- **Screenshot**: figure4.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Plot kind**: line (time series)
- **Axes**: X = time (linear; 0–20 training, 20–65 testing), Y = x (−20 to 20), y (−25 to 25), z (≈5 to 45), all linear

## Values
| Phase | Shown | NRMSE of inferred z | α |
|---|---|---|---|
| Training (a–c, 0–20) | x, y (blue); true z (blue) with inferred z (red) | 9.5 ± 0.1 × 10^-3 | 0.05 |
| Testing (d–f, 20–65) | x, y (blue, inputs); true z with inferred z | 1.75 ± 0.3 × 10^-2 | 0.05 |

## Trend summary
Inferred z overlays true z (purple trace) in both phases; the testing NRMSE is about 1.8× the training NRMSE (*ARA computation*: 1.75×10^-2 / 9.5×10^-3 ≈ 1.84), which the text describes as «nearly identical». Code note (D14): z is inferred at the same time index as the newest x, y tap.
- **Supports**: C09, C14
