# Figure 9: Difference between leaky and gold standard performance for various types of leakage and four sample sizes

- **Source**: Figure 9, Results "Effect of sample size" (paper.pdf p. 7)
- **Caption**: "Difference between leaky and gold standard performance for various types of leakage and four sample sizes (N = 100, 200, 300, 400). Rows represent the dataset, and columns show the phenotype. For each leakage type (x-axis), there are four results (N = 100, 200, 300, 400). For each sample size, we repeated 10 random seeds of resampling for 10 iterations of 5-fold cross-validation. Boxplot elements were defined as follows: the center line is the median across all subsampling seeds and cross-validation iterations; box limits are the upper and lower quartiles; whiskers are 1.5x the interquartile range; points are outliers. See also Supplementary Fig. 9. ABCD Adolescent Brain Cognitive Development, HBN Healthy Brain Network, HCPD Human Connectome Project Development, PNC Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: figure9.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate for visual readings (marked ≈); the exact rows below are recomputed from the paper's Source Data (sheet `figure_9`), not read from pixels
- **Reading confidence**: medium (visual readings); high (Source Data rows)
- **Plot kind**: box, 4 rows (datasets) × 3 columns (phenotypes), 4 boxes (N = 100/200/300/400) per pipeline
- **Axes**: X = leakage type (categorical: leaky feature selection, leaky site correction, leaky covariate regression, family leakage, subject leakage (20%)); Y = Δr = r_leaky − r_gold standard for one 5-fold run (unitless, scale: linear, ≈−0.5 to 1.2)

## Selected rows: ABCD matrix reasoning (Source Data; n = 100 evaluations = 10 resamples × 10 CV seeds; ARA-computed)
| Pipeline | N | median Δr | min Δr | max Δr |
|---|---|---|---|---|
| Leaky feature selection | 100 | 0.774 | 0.525 | 1.170 |
| Leaky feature selection | 400 | 0.577 | 0.094 | 0.709 |
| Leaky site correction | 100 | -0.024 | -0.132 | 0.062 |
| Leaky site correction | 400 | -0.030 | -0.108 | 0.027 |
| Leaky covariate regression | 100 | -0.049 | -0.183 | 0.123 |
| Leaky covariate regression | 400 | -0.053 | -0.105 | 0.009 |
| Family leakage | 100 | -0.000 | -0.350 | 0.250 |
| Family leakage | 400 | 0.001 | -0.118 | 0.129 |
| Subject leakage (20%) | 100 | 0.352 | -0.028 | 0.675 |
| Subject leakage (20%) | 400 | 0.293 | 0.170 | 0.428 |

All 240 dataset × phenotype × pipeline × N rows are in `../results/source_data_check.md` (section "Fig. 9").

## Trend summary
In most panels the boxes and whiskers narrow from N = 100 to N = 400; the paper names HBN age prediction as a case without large variability at small N. Leaky feature selection gives large positive Δr at all four sizes. *ARA observation*: in ABCD these subsample medians (≈0.5–0.8) are far larger than the full-sample ABCD feature-leakage deltas in Supplementary Fig. 5 (0.032–0.064 in `../results/source_data_check.md`). Leaky site correction and family leakage are centred near 0; leaky covariate regression is centred below 0 (most visibly ≈−0.15 to −0.2 for HBN and HCPD matrix reasoning).

## Claims supported
C07, C09
