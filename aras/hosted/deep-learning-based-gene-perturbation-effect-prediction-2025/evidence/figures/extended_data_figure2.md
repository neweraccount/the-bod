# Extended Data Figure 2: Alternative measures of the double perturbation prediction performance
- **Source**: Extended Data Fig. 2 (PDF p. 9); Source Data file `41592_2025_2772_MOESM6_ESM.xlsx` (sheets Panel A, Panel B); publisher image `41592_2025_2772_Fig4_ESM.jpg`
- **Caption**: "Alternative measures of the double perturbation prediction performance. (**a**) The Pearson delta measure calculates the correlation of the prediction and observations after subtracting the expression in the control condition. The correlation for the *no change* predictions could not be calculated because they were all zero. The horizontal red lines show the mean per model, and the dashed line indicates the correlation of the best-performing model. (**b**) Prediction error as a function of *n*, the number of read-out genes. Left: genes ranked by expression in the control condition, right: by differential expression between observed value and expression in the control condition. Note that sorting by differential expression is only possible if access to the ground truth is available and can thus not be applied in real-world use cases. The dashed line at *n* = 1000 is the choice in Panel **a** and elsewhere in this work."
- **Screenshot**: extended_data_figure2.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: values "computed by ARA from Source Data" `MOESM6`; no values were read off pixels.
- **Plot kind**: a beeswarm; b line (two facets)
- **Axes**: a: X = model (categorical), Y = Pearson delta, linear, −0.25 to 1.00. b: X = top n genes, **log** scale (ticks 1, 100, 10,000; label "top n genes (log-scale)"), Y = prediction error (L2), linear, ticks 0, 5, 10 (CPA leaves the plotted range).

## Panel a: mean Pearson delta per model (310 values per model)

Source Data `MOESM6` sheet "Panel A" (same rows as Fig. 1a):

| Model | mean Pearson delta |
|---|---|
| No change | not computable |
| Additive | 0.892 |
| scGPT | 0.527 |
| scFoundation | 0.537 |
| UCE* | 0.610 |
| scBERT* | 0.610 |
| Geneformer* | 0.773 |
| GEARS | 0.631 |
| CPA | 0.146 |

The dashed line is at the Additive mean (highest).

## Panel b: mean L2 at selected n

Source Data `MOESM6` sheet "Panel B", column `dist_mean` (mean over the 5 splits × 62 perturbations). The Source Data ranks are a grid that does not contain 1000; the nearest grid point, n = 1001, is shown. n = 19201 is the largest rank in the sheet.

| Model | expr n=10 | expr n=100 | expr n=1001 | expr n=19201 | DE n=10 | DE n=100 | DE n=1001 | DE n=19201 |
|---|---|---|---|---|---|---|---|---|
| No change | 0.395 | 1.385 | 5.620 | 7.492 | 2.870 | 4.583 | 6.757 | 7.492 |
| Additive | 0.233 | 0.725 | 2.767 | 4.304 | 0.815 | 1.550 | 2.853 | 4.304 |
| scGPT | 0.714 | 1.658 | 4.617 | 6.315 | 2.322 | 3.683 | 5.352 | 6.315 |
| scFoundation | 0.398 | 1.314 | 4.724 | 12.505 | 1.730 | 2.947 | 5.436 | 12.505 |
| UCE* | 0.349 | 1.154 | 4.281 | 5.981 | 2.398 | 3.610 | 5.084 | 5.981 |
| scBERT* | 0.349 | 1.154 | 4.281 | 5.981 | 2.398 | 3.610 | 5.084 | 5.981 |
| Geneformer* | 0.284 | 0.953 | 3.480 | 5.165 | 1.146 | 2.097 | 3.631 | 5.165 |
| GEARS | 0.363 | 1.182 | 4.097 | 6.568 | 1.652 | 2.833 | 4.633 | 6.568 |
| CPA | 2.511 | 4.564 | 12.211 | 23.951 | 1.930 | 4.719 | 11.859 | 23.951 |

("expr" = genes sorted by control expression; "DE" = genes sorted by differential expression.)

## Trend summary
- Additive has the highest Pearson delta and the lowest L2 at every n shown, for both gene orderings.
- scFoundation's error jumps between n = 1001 (4.724) and all genes (to 12.505), well above No change (7.492): its error is concentrated in lowly expressed genes.
- The ranking of the other models at n = 1001 matches Fig. 1a.
