# Figure 2: Single perturbation prediction
- **Source**: Fig. 2, main text, printed p. 1659 (PDF p. 3); Source Data file `41592_2025_2772_MOESM4_ESM.xlsx` (sheets Panel A, Panel C)
- **Caption**: "Single perturbation prediction. **a**, Beeswarm plot of the prediction errors for 134, 210 and 24 unseen single perturbations across two test–training splits (Methods). The prediction error is measured by the *L*2 distance between the mean predicted and observed expression profile of the *n* = 1,000 most highly expressed genes. The horizontal red lines show the mean per model, which, for the best-performing model, is extended by the dashed line. DL, deep learning; LM, linear model. **b**, Schematic of the LM and how it can accommodate available gene (**G**) or perturbation (**P**) embeddings. **c**, Forest plot comparing the performance of all models relative to the error of the ‘mean’ baseline. The point ranges show the overall mean and 95% confidence interval of the bootstrapped mean ratio between each model and the baseline for 134, 210 and 24 unseen single perturbations across two test–training splits. The opacity of the point range is reduced if the confidence interval contains 0. Source data for Fig. 2 are provided."
- **Screenshot**: figure2.png
- **Figure type**: mixed (a, c quantitative plots; b schematic diagram)
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: the tables below are "computed by ARA from Source Data" (`MOESM4`), not read off pixels. The 95% bootstrap intervals in panel c are not printed as numbers in the paper and are not in the Source Data; they come from 10,000 random resamples in the notebook (`notebooks/single_perturbation_analysis.Rmd:496-503`, `set.seed(1)` at line 513). ARA recomputed them from the Source Data with its own 10,000 resamples (table "Panel c: 95% bootstrap intervals" below); because the random draws differ from the notebook's, endpoints can differ from the plotted ones by Monte Carlo error (two runs with different seeds differed by at most 0.004).
- **Plot kind**: a beeswarm (3 facets: Replogle K562, Replogle RPE1, Adamson); c forest plot (point range)
- **Axes**: a: X = model (categorical), Y = prediction error (L2), linear, 0–10 (values above 10 appear at the top edge; Source Data maxima 12.78 K562, 15.12 RPE1, 10.88 Adamson). c: X = "Error relative to mean baseline (lower is better)", **log2** scale (ticks 0.9, 1.0, 1.1; `scale_x_continuous(trans = scales::log2_trans(), ...)` at `notebooks/single_perturbation_analysis.Rmd:550`), Y = model (categorical).

## Panel a: mean L2 per model and dataset

Computed by ARA from Source Data `MOESM4` sheet "Panel A" (all rows; 262 K562, 413 RPE1 and 48 Adamson rows per model = test + val perturbations of both splits).

| Model | Replogle K562 | Replogle RPE1 | Adamson |
|---|---|---|---|
| Mean | 4.193 | 5.534 | 3.936 |
| LM based on training | 4.097 | 5.390 | 4.081 |
| scGPT | 4.437 | 5.991 | 4.951 |
| UCE* | 4.200 | 5.507 | 3.936 |
| scBERT* | 4.192 | 5.528 | 3.878 |
| Geneformer* | 4.236 | 5.494 | 3.908 |
| GEARS | 4.079 | 6.113 | 3.867 |

Rows per split in the Source Data: K562 134 (seed 1) and 128 (seed 2); RPE1 210 (seed 1) and 203 (seed 2); Adamson 24 and 24. The caption's "134, 210 and 24" equal the seed-1 counts only (see "Discrepancies").

## Panel b: schematic (visual description)
- **Components**: blue matrix **Y** (tall), an approximately-equal sign, green tall-thin **G**, small yellow square **W**, wide-short salmon **P**ᵀ.
- **Connections**: Y is approximated by G · W · Pᵀ (matrix product written left to right).
- **What it conveys**: the bilinear linear model of equation (1); either G (read-out genes × K) or P (perturbations × L) can be fixed from an external embedding while W is fitted.

## Panel c: mean of per-perturbation L2 ratio (model / Mean baseline)

Computed by ARA from Source Data `MOESM4` sheet "Panel C" with the notebook's filtering (`notebooks/single_perturbation_analysis.Rmd:515-527`): rows with `train != "train"`; for K562 the reference-P model is `lpm_rpe1PertEmb`, for RPE1 and Adamson it is `lpm_k562PertEmb`; the ratio is `l2 / l2.mean` per perturbation and split; the point is the mean ratio (the notebook's bootstrap mean converges to this value). Rows per model: K562 214, RPE1 224, Adamson 20.

| Model | Replogle K562 | Replogle RPE1 | Adamson |
|---|---|---|---|
| Mean | 1.000 | 1.000 | 1.000 |
| LM with G and P from training | 0.991 | 0.958 | 1.030 |
| scGPT | 1.091 | 1.138 | 1.286 |
| UCE* | 1.004 | 0.994 | 1.000 |
| scBERT* | 0.999 | 0.998 | 1.003 |
| Geneformer* | 1.009 | 0.981 | 1.002 |
| GEARS | 1.001 | 1.096 | 0.943 |
| LM with G from scFoundation | 0.946 | 0.953 | 0.961 |
| LM with G from scGPT | 0.974 | 0.959 | 0.983 |
| LM with random G | 1.004 | 0.994 | 1.000 |
| LM with P from GEARS | 1.003 | 0.989 | 1.014 |
| LM with random P | 1.003 | 1.003 | 1.106 |
| LM with P from Replogle | 0.886 | 0.894 | 0.858 |

The plotted x range is 0.85–1.105 (`coord_cartesian(xlim = c(0.85, 1.105), clip = "on")`, `notebooks/single_perturbation_analysis.Rmd:555`); arrows at the plot edge mark confidence intervals that run past it (`notebooks/single_perturbation_analysis.Rmd:540-547`). Point estimates beyond the range: scGPT on RPE1 (1.138) and Adamson (1.286) and LM with random P on Adamson (1.106). Point estimates inside the range whose intervals run past an edge: scGPT on K562, GEARS on RPE1 and LM with G and P from training on Adamson (right edge), and LM with P from Replogle on Adamson (left edge; point 0.858).

## Panel c: 95% bootstrap intervals (recomputed by ARA)

Recomputed by ARA from Source Data `MOESM4` sheet "Panel C" with the notebook's procedure (same filtering and ratio as the table above; percentile interval of the mean ratio over 10,000 resamples with replacement of the per-perturbation ratios, 2.5% and 97.5% quantiles). These are not the authors' plotted draws (see Data provenance). "contains 1" marks intervals with lower end below 1 and upper end above 1, the condition the code uses to fade a point range (`notebooks/single_perturbation_analysis.Rmd:535`); in every case it agrees with which point ranges are faded in the figure. Rows: K562 214, RPE1 224, Adamson 20.

| Model | Replogle K562 | Replogle RPE1 | Adamson |
|---|---|---|---|
| LM with G and P from training | 0.975–1.007 (contains 1) | 0.943–0.973 | 0.961–1.103 (contains 1) |
| scGPT | 1.069–1.112 | 1.111–1.165 | 1.204–1.379 |
| UCE* | 1.001–1.006 | 0.991–0.996 | 0.9997–1.0001 (contains 1) |
| scBERT* | 0.9986–0.9999 | 0.9980–0.9988 | 0.970–1.035 (contains 1) |
| Geneformer* | 0.999–1.021 (contains 1) | 0.972–0.989 | 0.986–1.017 (contains 1) |
| GEARS | 0.979–1.023 (contains 1) | 1.059–1.133 | 0.877–1.002 (contains 1) |
| LM with G from scFoundation | 0.941–0.952 | 0.948–0.957 | 0.941–0.982 |
| LM with G from scGPT | 0.964–0.984 | 0.951–0.968 | 0.956–1.013 (contains 1) |
| LM with random G | 1.001–1.006 | 0.991–0.996 | 0.9998–1.0002 (contains 1) |
| LM with P from GEARS | 0.998–1.007 (contains 1) | 0.982–0.997 | 0.996–1.031 (contains 1) |
| LM with random P | 0.998–1.007 (contains 1) | 0.998–1.008 (contains 1) | 1.045–1.168 |
| LM with P from Replogle | 0.863–0.911 | 0.865–0.925 | 0.755–0.953 |

The Mean baseline's ratio is 1 for every perturbation, so it has no interval. On Adamson the upper end for LM with G and P from training (1.103) lies just inside the plotted range, but the figure draws a right-edge arrow for it, so the authors' upper end exceeded 1.105; ARA's two resampling runs gave 1.103 and 1.105.

## Trend summary
- Panel a: in each dataset the model means lie close together; scGPT has the highest mean L2 in K562 and Adamson, GEARS in RPE1. The dashed best-model line is GEARS (K562, Adamson) and LM based on training (RPE1).
- Panel c: only "LM with P from Replogle" lies clearly below 1 on all three datasets. LMs with scFoundation or scGPT gene embeddings lie below 1; random G or random P stays within 0.994–1.004 except random P on Adamson (worse). scGPT is above 1 on all three datasets.

## Discrepancies (paper vs code/data)
- The caption says opacity is reduced "if the confidence interval contains 0", but the plotted quantity is a ratio and the code tests whether the interval contains 1: `includes_zero = l2$conf.lower < 1 & l2$conf.higher > 1` (`notebooks/single_perturbation_analysis.Rmd:535`).
- The caption gives "134, 210 and 24" perturbations for both panels. Panel a's Source Data has 262/413/48 rows per model (two splits), and panel c uses 214/224/20 test/val rows after restricting to perturbations with predictions from all models, including the transfer models. The Methods give a third set of counts, "73 perturbations for Adamson, 398 for Replogle K562 and 629 for Replogle RPE1", which do not match the number of unique perturbations in either sheet (Panel A: 40 Adamson, 216 K562, 353 RPE1).
- The x axis of panel c is log2-scaled in the code; the caption does not say so.
