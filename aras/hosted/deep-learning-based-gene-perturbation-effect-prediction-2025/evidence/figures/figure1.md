# Figure 1: Double perturbation prediction
- **Source**: Fig. 1, main text, printed p. 1658 (PDF p. 2); Source Data file `41592_2025_2772_MOESM3_ESM.xlsx` (sheets Panel A, B, C, E, F)
- **Caption**: "Double perturbation prediction. **a**, Beeswarm plot of the prediction errors for 62 double perturbations across five test–training splits. The prediction error is measured by the *L*2 distance between the predicted and the observed expression profile of the *n* = 1,000 most highly expressed genes. The horizontal red lines show the mean per model, which, for the best-performing model, is extended by the dashed line. **b**, Scatterplots of observed versus predicted expression from one example of the 62 double perturbations. The numbers indicate error measured by the *L*2 distance and the Pearson delta (*R*2). **c**, TPR (recall) of the interaction predictions as a function of the false discovery proportion. FN, false negative; FP, false positive; TP, true positive. **d**, Schematic of the classification of interactions based on the difference from the additive expectation (the error bars show the additive range). **e**, Bar chart of the composition of the observed interaction classes. **f**, Top: scatterplot of observed versus predicted expression compared to the additive expectation. Each point is one of the 1,000 read-out genes under one of the 62 double perturbations across five test–training splits. The 500 predictions that deviated most from the additive expectation are depicted with bigger and more saturated points. Bottom: mosaic plots that compare the composition of highlighted predictions from the top panel stratified by the interaction class of the prediction. The width of the bars is scaled to match the number of instances. Source data for Fig. 1 are provided. expr., expression."
- **Screenshot**: figure1.png
- **Figure type**: mixed (a, b, c, e, f quantitative plots; d schematic diagram)
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: printed data labels (panels b, e, f) are transcribed from the figure. All other values below are "computed by ARA from Source Data" (the publisher's `MOESM3` workbook that the plots were drawn from), not read off pixels. Values are rounded to 3–4 decimals; the full-precision values are in the workbook.
- **Plot kind**: a beeswarm; b scatter (3 × 3 facets); c line; e stacked bar; f scatter + mosaic bars
- **Axes**: a: X = model (categorical), Y = prediction error (L2), linear, 0–12.5. b: X = observed minus control expression, linear, −1 to 1; Y = predicted minus control expression, linear, −1 to 1. c: X = false discovery proportion FP/(FP+TP), linear, 0–1; Y = true positive rate TP/(TP+FN), **log** scale (ticks 0.01, 0.10, 1.00). e: Y = percentage of read-out gene × double-perturbation values, linear (left bar 0–100%, right zoom bar 96–100%). f top: X = observed expression minus additive expectation, linear, ticks −0.8 to 0.8; Y = predicted expression minus additive expectation, linear, −1 to 1. f bottom: X = proportion of observed interaction classes, linear 0–100%.

## Panel a: L2 prediction error per model (5 splits × 62 held-out double perturbations = 310 values per model)

Computed by ARA from Source Data `MOESM3` sheet "Panel A" (rows with `train` in {test, val}; 155 test + 155 val rows per model).

| Model | rows | mean L2 (red line) | median L2 | mean Pearson delta (same rows; plotted in Extended Data Fig. 2a) |
|---|---|---|---|---|
| No change | 310 | 5.616 | 5.635 | not computable (all predicted changes are 0) |
| Additive | 310 | 2.766 | 2.419 | 0.892 |
| scGPT | 310 | 4.616 | 4.418 | 0.527 |
| scFoundation | 310 | 4.722 | 4.591 | 0.537 |
| UCE* | 310 | 4.279 | 4.070 | 0.610 |
| scBERT* | 310 | 4.279 | 4.069 | 0.610 |
| Geneformer* | 310 | 3.478 | 3.194 | 0.773 |
| GEARS | 310 | 4.096 | 3.783 | 0.631 |
| CPA | 310 | 12.205 | 12.348 | 0.146 |

The dashed line extends the Additive mean (lowest mean L2). The y axis ends at 12.5; CPA values range up to 18.115 in the Source Data, so CPA points above the axis limit appear drawn at the top edge. The highlighted orange point in each column is the example CEBPE+CEBPB (seed 1) shown in panel b.

## Panel b: example CEBPE+CEBPB (printed labels; exact Source Data values in brackets)

| Model | printed L2 | printed R² (Pearson delta) | Source Data L2 | Source Data Pearson delta |
|---|---|---|---|---|
| No change | 8.5 | NA | 8.500 | NA |
| Additive | 4.7 | 0.93 | 4.661 | 0.927 |
| scGPT | 7.1 | 0.53 | 7.059 | 0.532 |
| scFoundation | 4.4 | 0.79 | 4.417 | 0.788 |
| UCE* | 6.4 | 0.68 | 6.391 | 0.683 |
| scBERT* | 6.4 | 0.68 | 6.391 | 0.684 |
| Geneformer* | 2.9 | 0.93 | 2.850 | 0.927 |
| GEARS | 6.5 | 0.63 | 6.459 | 0.627 |
| CPA | 14.8 | 0.14 | 14.842 | 0.142 |

Source Data rows: sheet "Panel A", `perturbation == "CEBPE+CEBPB"`, `seed == 1` (a `val` row).

## Panel c: TPR at selected false discovery proportions

Computed by ARA from Source Data `MOESM3` sheet "Panel C" (curve already averaged over the five splits on a 101-point FDP grid; values read at the grid points).

| Model | TPR at FDP 0.05 | TPR at FDP 0.10 | TPR at FDP 0.25 | TPR at FDP 0.50 | TPR at FDP 0.75 |
|---|---|---|---|---|---|
| No change | 0.0040 | 0.0066 | 0.0666 | 0.2720 | 0.5453 |
| scGPT | 0.0026 | 0.0034 | 0.0445 | 0.2100 | 0.4905 |
| scFoundation | 0.0024 | 0.0033 | 0.0089 | 0.1037 | 0.2619 |
| UCE* | 0.0022 | 0.0029 | 0.0278 | 0.2157 | 0.4830 |
| scBERT* | 0.0022 | 0.0029 | 0.0278 | 0.2153 | 0.4827 |
| Geneformer* | 0.0021 | 0.0026 | 0.0068 | 0.0322 | 0.2656 |
| GEARS | 0.0008 | 0.0013 | 0.0090 | 0.0608 | 0.2894 |
| CPA | 0.0005 | 0.0006 | 0.0008 | 0.0011 | 0.0839 |

The Additive model has no curve: by construction it predicts no interactions.

## Panel d: schematic (visual description)
- **Components**: left, "Training data": bars of log expression of one read-out gene for No perturbation, Perturbation A and Perturbation B (top row: both increase; bottom row: both decrease). Right, "Observed/Predicted interaction class of perturbation A + B": four bars labelled Additive (non-interaction), Buffering, Synergy, Opposite, with the y axis "LFC compared to control" and a 0 line.
- **Connections**: arrows stack the two single-perturbation changes (red = A, teal = B) onto the control level; the additive bar carries an error bar ("additive range").
- **What it conveys**: an observed or predicted double-perturbation value inside the additive range is "Additive"; between the control level and the additive expectation is "Buffering"; beyond the additive expectation is "Synergy"; on the other side of the control level is "Opposite".

## Panel e: composition of observed interaction classes (printed axis; counts from Source Data)

Source Data `MOESM3` sheet "Panel E" (124 double perturbations × 1,000 read-out genes = 124,000 values, full dataset, seed 1):

| Class | count | fraction |
|---|---|---|
| Additive | 118,965 | 0.959395 |
| Buffering | 2,878 | 0.023210 |
| Other | 1,396 | 0.011258 |
| Synergy | 761 | 0.006137 |
| Opposite | 0 | 0 |

Buffering + Other + Synergy = 5,035, the number of interactions stated in the main text.

## Panel f bottom: mosaic counts among the 500 most-deviating predictions per model (printed n labels)

| Model | Synergy n | Buffering n | Opposite n |
|---|---|---|---|
| No change | 0 | 500 | 0 |
| Additive | 0 | 0 | 0 |
| scGPT | 0 | 351 | 149 |
| scFoundation | 5 | 221 | 274 |
| UCE* | 0 | 333 | 167 |
| scBERT* | 0 | 333 | 167 |
| Geneformer* | 81 | 189 | 230 |
| GEARS | 17 | 267 | 216 |
| CPA | 80 | 17 | 403 |

Each row's predicted-class counts sum to 500 (except Additive, which predicts no deviations). The horizontal length of each coloured segment (observed class composition within the predicted class) is shown graphically only; it was not digitised.

## Trend summary
- Panel a: every deep learning model has a higher mean L2 than the Additive baseline; Geneformer* is closest; CPA is worse than No change.
- Panel b: for the example, the Additive and Geneformer* predictions follow the diagonal; scGPT, UCE* and scBERT* predictions are compressed toward zero change; CPA is scattered.
- Panel c: the No change curve lies above all model curves across the FDP range shown in the table; CPA's TPR stays below 0.002 up to FDP 0.50 and reaches 0.0839 at FDP 0.75.
- Panel f: No change, scGPT, UCE*, scBERT* and GEARS predict buffering more often than opposite among their top 500 deviations; scFoundation (221 buffering vs 274 opposite), Geneformer* (189 vs 230) and CPA (17 vs 403) predict opposite more often, which disagrees with the main text's "All models mostly predicted buffering interactions" (D18 in `logic/solution/constraints.md`). Synergy predictions are rare (at most 81 of 500) and, where present, mostly fall on observed non-synergy classes.
