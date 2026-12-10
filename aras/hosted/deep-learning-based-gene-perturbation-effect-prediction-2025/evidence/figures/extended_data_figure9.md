# Extended Data Figure 9: Analysis how differential expression between K562 and RPE1 effects prediction accuracy of transfer learning
- **Source**: Extended Data Fig. 9 (PDF p. 17); Source Data file `41592_2025_2772_MOESM11_ESM.xlsx` (sheets Panel A, Panel C; there is no Panel B sheet); publisher image `41592_2025_2772_Fig11_ESM.jpg`
- **Caption**: "Analysis how differential expression between K562 and RPE1 effects prediction accuracy of transfer learning. (**a**) Scatter plot of the mean gene expression for shared genes between RPE1 and K562 without perturbation. The dashed line indicates the diagonal. (**b**) Scatter plot of the absolute prediction error per read-out gene against the differential expression of that gene between RPE1 and K562. Each point is one read-out gene from one of the 122 double perturbations from five test-training splits. The blue line shows the linear fit with a slope indicated in the subtitle. (**c**) Scatter plot of the Pearson delta score per perturbation for the RPE1 dataset against the differential expression of the perturbation target gene between RPE1 and K562. The blue line shows the linear fit with a slope indicated in the subtitle, and the shaded area indicates the standard error of the fit."
- **Screenshot**: extended_data_figure9.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high (printed correlation and slopes)
- **Plot kind**: scatter with linear fit (a: 1 facet; b: 2 facets; c: 2 facets)
- **Axes**: a: X = expression in K562, linear, ticks 1–5; Y = expression in RPE1, linear, ticks 1–4. b: X = absolute difference of gene expression in RPE1 and K562, linear, 0–4; Y = absolute difference of predicted and observed, linear, 0–3. c: X = absolute difference of perturbation target gene expression in RPE1 and K562, linear, 0–3; Y = Pearson Delta, linear, ticks 0.0–1.0.

## Printed values and ARA recomputation from Source Data

| Panel | Printed label | Printed value | Recomputed by ARA from Source Data | Source Data scope |
|---|---|---|---|---|
| a | Correlation | 0.81 | 0.8106 (Pearson correlation of `k562_baseline` and `rpe1_baseline`) | sheet "Panel A", 2,832 shared genes |
| b, left | "Trained on K562 to predict RPE1", slope | 0.08 | not recomputable (no Source Data for panel b) | — |
| b, right | "Trained on RPE1 to predict K562", slope | 0.04 | not recomputable | — |
| c, left | "Trained on K562 to predict RPE1", slope | −0.19 | −0.1872 (least-squares slope of `r2_delta` on abs(`rpe1_baseline` − `k562_baseline`)) | sheet "Panel C", `data == "rpe1"`: 344 rows, 203 with finite values |
| c, right | "Trained on RPE1 to predict K562", slope | −0.15 | −0.1549 | sheet "Panel C", `data == "k562"`: 319 rows, 203 with finite values |

## Trend summary
- Baseline expression of shared genes is correlated between the two cell lines but with many genes off the diagonal (panel a).
- The transfer model's per-gene error grows with the gene's expression difference between cell lines (positive slopes, panel b).
- The transfer model's per-perturbation Pearson delta falls as the target gene's expression difference between cell lines grows (negative slopes in both directions, panel c).

## Discrepancies
- The panel b caption says each point is a read-out gene "from one of the 122 double perturbations from five test-training splits". Panel b compares the K562 and RPE1 single perturbation datasets (transfer of P between Replogle cell lines), which have no double perturbations and two splits; "122 double perturbations" is the number of distinct double perturbations in the Norman benchmark (Fig. 1 Source Data). The caption therefore does not describe panel b correctly; the actual number of points is not stated.
- The panel c caption says "for the RPE1 dataset", but panel c shows both directions (predicting RPE1 from K562 and K562 from RPE1).
