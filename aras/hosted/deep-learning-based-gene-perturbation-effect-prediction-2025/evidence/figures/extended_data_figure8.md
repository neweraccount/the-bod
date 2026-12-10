# Extended Data Figure 8: Alternative measures of the single perturbation prediction performance
- **Source**: Extended Data Fig. 8 (figure on PDF p. 15, caption on PDF p. 16: "See next page for caption"); Source Data file `41592_2025_2772_MOESM10_ESM.xlsx` (sheets Panel A, Panel B); publisher image `41592_2025_2772_Fig10_ESM.jpg`
- **Caption**: "Alternative measures of the single perturbation prediction performance. (**a**) The Pearson delta measure calculates the correlation of the prediction and observations after subtracting the expression in the control condition. The horizontal red lines show the mean per model and the dashed line indicates the correlation of the best-performing model. (**b**) Prediction error as a function of *n*, the number of read-out genes. Top: genes ranked by expression in the control condition. Bottom: by differential expression between observed value and expression in the control condition. Note that sorting by differential expression is only possible if access to the ground truth is available and can thus not be applied in real-world use cases. The dashed line at *n* = 1000 is the choice in Panel **a** and elsewhere in this work. *LM*: linear model, *DL*: deep learning."
- **Screenshot**: extended_data_figure8.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: values "computed by ARA from Source Data" `MOESM10`; no values were read off pixels. Panel B of the Source Data contains only the expression-sorted curves (top row of panel b); the differential-expression-sorted curves (bottom row) have no Source Data and are described by trend, with a few approximate values read from the figure and marked "about".
- **Plot kind**: a beeswarm (3 facets); b line (2 rows × 3 datasets)
- **Axes**: a: X = model (categorical), Y = Pearson Delta, linear, 0.00–1.00 (lower values not shown). b: X = number of genes, **log** scale (ticks 1, 10, 100, 1000; "Number of genes (log-scale)"); Y = mean prediction error, linear (K562 ticks 0–6, RPE1 0–8, Adamson 0–5).

## Panel a: mean Pearson delta (all Source Data rows; 262 K562, 413 RPE1, 48 Adamson per model)

| Model | Replogle K562 | Replogle RPE1 | Adamson |
|---|---|---|---|
| Mean | 0.408 | 0.678 | 0.724 |
| LM based on training | 0.436 | 0.680 | 0.717 |
| scGPT | 0.316 | 0.588 | 0.595 |
| UCE* | 0.409 | 0.680 | 0.724 |
| scBERT* | 0.408 | 0.678 | 0.728 |
| Geneformer* | 0.404 | 0.678 | 0.726 |
| GEARS | 0.388 | 0.636 | 0.726 |

## Panel b (top row, genes sorted by expression): mean L2 at selected n

The Source Data rank grid does not contain 1000; n = 1001 is the nearest grid point. Values at n = 1001 agree with the Fig. 2a means to within 0.001.

| Model | K562 n=10 | K562 n=100 | K562 n=1001 | RPE1 n=10 | RPE1 n=100 | RPE1 n=1001 | Adamson n=10 | Adamson n=100 | Adamson n=1001 |
|---|---|---|---|---|---|---|---|---|---|
| Mean | 0.596 | 1.866 | 4.194 | 0.759 | 2.508 | 5.535 | 0.820 | 1.796 | 3.937 |
| LM based on training | 0.565 | 1.838 | 4.098 | 0.742 | 2.437 | 5.391 | 0.864 | 1.876 | 4.082 |
| scGPT | 0.814 | 2.004 | 4.438 | 0.906 | 2.745 | 5.992 | 1.016 | 2.185 | 4.952 |
| UCE* | 0.603 | 1.875 | 4.200 | 0.750 | 2.489 | 5.507 | 0.820 | 1.796 | 3.936 |
| scBERT* | 0.596 | 1.865 | 4.192 | 0.758 | 2.505 | 5.528 | 0.797 | 1.752 | 3.879 |
| Geneformer* | 0.598 | 1.892 | 4.236 | 0.757 | 2.490 | 5.494 | 0.819 | 1.781 | 3.909 |
| GEARS | 0.610 | 1.851 | 4.079 | 1.373 | 3.195 | 6.114 | 0.645 | 1.783 | 3.867 |

## Trend summary
- Panel a: on K562 and RPE1 no deep learning model's mean Pearson delta exceeds that of the LM based on training (UCE* ties it on RPE1 at 0.680). On Adamson, scBERT* (0.728), Geneformer* (0.726) and GEARS (0.726) are marginally above the Mean baseline (0.724) and the LM (0.717). scGPT is lowest on all three datasets.
- Panel b, top row (genes sorted by expression; Source Data): curves are close together on K562 and Adamson; GEARS is worst on RPE1 across n; scGPT is worst on Adamson for large n. On Adamson at n = 10, GEARS (0.645) and scBERT* (0.797) are below both baselines (Mean 0.820, LM 0.864).
- Panel b, bottom row (genes sorted by differential expression; read from the figure, approximate, no Source Data): the ordering differs from the top row. Replogle K562: scGPT has the lowest error for n up to about 10 (about 0.5 against about 1.0 for the other models at n = 1) and the highest for n above a few hundred; GEARS is slightly lowest from about n = 20 to about 1,000. Replogle RPE1: scGPT has the highest error from about n = 2 to about 2,000; GEARS has the lowest error up to about n = 200, then rises and is highest at the largest n. Adamson: scGPT is lowest at n = 1 and highest from about n = 20; GEARS is lowest from about n = 10 to about 1,000 and rises above the baselines at the largest n.
