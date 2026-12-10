# Supplementary Figure 9: Difference in median performances across 10 random seeds of 5-fold cross-validation

- **Source**: Supplementary Figure 9, Supplementary Information section S4 (MOESM1 p. 10)
- **Caption**: "Supplementary Figure 9. Difference in median performances across 10 random seeds of 5-fold cross-validation, related to Figure 9. Rows represent the dataset, and columns show the phenotype. For each leakage type (x-axis), there are four results (N=100, 200, 300, 400). For each sample size, we repeated 10 random seeds of resampling for 10 iterations of 5-fold cross-validation. Boxplot elements were defined as follows: the center line is the median across 10 iterations; box limits are the upper and lower quartiles; whiskers are 1.5x the interquartile range; points are outliers. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure9.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate for visual readings (marked ≈); exact rows below are recomputed from the paper's Source Data (sheet `figure_s9`), not read from pixels
- **Reading confidence**: medium (visual); high (Source Data rows)
- **Plot kind**: box, 4 rows (datasets) × 3 columns (phenotypes), 4 boxes per pipeline (N = 100/200/300/400)
- **Axes**: X = leakage type (categorical); Y = Δr = r_leaky − r_gold standard, where each r is the median over 10 CV seeds for one resample (unitless, scale: linear, ≈−0.4 to 1.1)

## Selected rows: ABCD matrix reasoning, N = 400 (n = 10 resamples; ARA-computed), against the single-run rows of Fig. 9
| Pipeline | Median-of-10-seeds Δr range (Supp. Fig. 9) | Single-run Δr range (Fig. 9) | Paper: «Δrmultiple» | Paper: «Δrsingle» |
|---|---|---|---|---|
| Leaky feature selection | 0.171 to 0.666 | 0.094 to 0.709 | 0.17–0.67 | 0.10–0.71 |
| Leaky site correction | -0.064 to 0.007 | -0.108 to 0.027 | −0.11–0.03 | –0.06–0.01 |
| Leaky covariate regression | -0.080 to -0.012 | -0.105 to 0.009 | −0.08 to −0.01 | −0.10–0.01 |
| Family leakage | -0.017 to 0.037 | -0.118 to 0.129 | −0.02–0.04 | −0.12–0.13 |
| Subject leakage (20%) | 0.208 to 0.332 | 0.170 to 0.428 | 0.21–0.33 | 0.17–0.43 |

Paper quotes are from Results "Effect of sample size" (p. 5). For leaky site correction the paper's two ranges match the Source Data with the labels swapped (D03 in `../results/discrepancies.md`); the other rows agree within rounding, except that the single-run feature-leakage minimum is 0.094 in the Source Data against 0.10 in the text (D03).

## Trend summary
Compared with Fig. 9, the boxes are narrower at every N, and site, covariate and family leakage collapse towards ≈0; feature and subject leakage stay clearly positive.

## Claims supported
C07
