# Figure 7: Performance differences between all pipelines and the gold standard across all datasets and phenotypes

- **Source**: Figure 7, Results "Evaluation of performance in additional datasets" (paper.pdf p. 5)
- **Caption**: "Evaluation of performance differences between all pipelines and the gold standard pipeline across all datasets and phenotypes for Pearson's r and q2. The plots are ranked from the most inflated performance (top) to the most deflated performance (bottom) by two different performance metrics, a) Pearson's r and b) q2. Boxplot elements were defined as follows: the center line is the median across all datasets, phenotypes, and iterations (100 per dataset/phenotype combination); box limits are the upper and lower quartiles; whiskers are 1.5x the interquartile range; points are outliers. See also Supplementary Figs. 5 and 6."
- **Screenshot**: figure7.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels for the pipeline order; the medians and quartiles below are recomputed from the paper's Source Data (sheet `figure_7`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: box (horizontal), two panels (a: Δr, b: Δq²)
- **Axes**: a) X = Δr = r − r_gold standard (unitless, scale: linear, ≈−0.17 to 0.57); b) X = Δq² = q² − q²_gold standard (unitless, scale: linear, ≈−0.3 to 0.5); Y = pipeline (categorical)

## Pooled per-seed deltas (Source Data sheet `figure_7`; ARA-computed; n = rows pooled over dataset × phenotype × seed)
| Pipeline (order in panel a) | median Δr | Q1 Δr | Q3 Δr | median Δq² | Q1 Δq² | Q3 Δq² | n |
|---|---|---|---|---|---|---|---|
| Leaky feature selection | 0.091 | 0.039 | 0.278 | 0.082 | 0.033 | 0.214 | 1200 |
| Subject leakage (20%) | 0.080 | 0.052 | 0.199 | 0.079 | 0.039 | 0.144 | 1200 |
| Subject leakage (10%) | 0.045 | 0.029 | 0.111 | 0.039 | 0.020 | 0.074 | 1200 |
| No site or covariate | 0.043 | 0.020 | 0.059 | 0.015 | 0.001 | 0.032 | 900 |
| No covariate regression | 0.035 | 0.009 | 0.048 | 0.006 | -0.008 | 0.027 | 1200 |
| Subject leakage (5%) | 0.025 | 0.014 | 0.059 | 0.019 | 0.009 | 0.041 | 1200 |
| No site correction | 0.007 | 0.002 | 0.011 | 0.005 | 0.002 | 0.009 | 900 |
| Family leakage | 0.001 | -0.005 | 0.008 | 0.000 | -0.004 | 0.005 | 600 |
| Leaky site correction | -0.004 | -0.008 | 0.000 | -0.002 | -0.004 | 0.000 | 900 |
| Leaky covariate regression | -0.019 | -0.052 | -0.007 | -0.027 | -0.063 | -0.005 | 1200 |

The n column reflects which datasets have each pipeline: site pipelines exclude PNC (no site field), family leakage is ABCD and HCPD only.

## Trend summary
Both panels order the pipelines the same way at the extremes: leaky feature selection and 20% subject leakage are the most inflated, and leaky covariate regression is the only pipeline whose box lies wholly below zero. Family leakage and leaky site correction are centred on ≈0. In panel b the q² boxes for subject leakage (5%), no covariate regression and no site or covariate are drawn in a different order from panel a.

## Claims supported
C01, C02, C03, C04, C05
