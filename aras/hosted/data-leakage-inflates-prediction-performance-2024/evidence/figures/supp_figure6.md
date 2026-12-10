# Supplementary Figure 6: Evaluation of leakage in ABCD, HBN and PNC with q² (ridge)

- **Source**: Supplementary Figure 6, Supplementary Information section S4 (MOESM1 p. 7)
- **Caption**: "Supplementary Figure 6. Evaluation of leakage in ABCD, HBN, and PNC with a metric of q2, related to Figure 7. Rows represent different leakage types, and columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure6.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = q² per panel (unitless, scale: linear; each panel has its own range); Y = density (scale: linear, unlabelled) (the first ABCD panel's x label reads "Pearson's r" in the rendered figure although the panel shows q²)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| ABCD | 0.06 | 0.00 | 0.06 |
| HBN | 0.57 | -0.21 | 0.08 |
| PNC | 0.41 | -0.15 | 0.06 |

## Median q² per pipeline (Source Data sheet `figure_s1`, ridge, 100 seeds per cell)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.063 | 0.002 | 0.057 | 0.574 | -0.212 | 0.083 | 0.412 | -0.151 | 0.055 |
| No covariate regression | 0.059 | 0.020 | 0.062 | 0.585 | -0.174 | 0.083 | 0.461 | -0.174 | 0.037 |
| No site correction | 0.069 | 0.006 | 0.072 | 0.572 | -0.207 | 0.087 |  |  |  |
| No site or covariate | 0.065 | 0.022 | 0.073 | 0.586 | -0.165 | 0.078 |  |  |  |
| Leaky feature selection | 0.089 | 0.035 | 0.078 | 0.608 | 0.260 | 0.135 | 0.531 | 0.202 | 0.207 |
| Leaky site correction | 0.058 | -0.001 | 0.054 | 0.574 | -0.211 | 0.080 |  |  |  |
| Leaky covariate regression | 0.063 | -0.003 | 0.053 | 0.561 | -0.244 | 0.040 | 0.409 | -0.214 | -0.010 |
| Family leakage | 0.064 | 0.003 | 0.058 |  |  |  |  |  |  |
| Subject leakage (5%) | 0.072 | 0.011 | 0.067 | 0.594 | -0.136 | 0.100 | 0.441 | -0.110 | 0.076 |
| Subject leakage (10%) | 0.079 | 0.020 | 0.076 | 0.609 | -0.071 | 0.114 | 0.464 | -0.057 | 0.102 |
| Subject leakage (20%) | 0.092 | 0.034 | 0.091 | 0.641 | 0.028 | 0.137 | 0.507 | 0.034 | 0.175 |

## Δq² = median(pipeline) − median(gold standard)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | -0.004 | 0.017 | 0.005 | 0.010 | 0.038 | -0.000 | 0.049 | -0.023 | -0.019 |
| No site correction | 0.006 | 0.004 | 0.015 | -0.002 | 0.005 | 0.004 |  |  |  |
| No site or covariate | 0.002 | 0.020 | 0.016 | 0.011 | 0.047 | -0.006 |  |  |  |
| Leaky feature selection | 0.026 | 0.033 | 0.021 | 0.033 | 0.472 | 0.051 | 0.119 | 0.353 | 0.152 |
| Leaky site correction | -0.005 | -0.003 | -0.003 | 0.000 | 0.001 | -0.003 |  |  |  |
| Leaky covariate regression | -0.000 | -0.005 | -0.004 | -0.013 | -0.032 | -0.043 | -0.003 | -0.062 | -0.065 |
| Family leakage | 0.001 | 0.000 | 0.001 |  |  |  |  |  |  |
| Subject leakage (5%) | 0.009 | 0.009 | 0.010 | 0.020 | 0.075 | 0.016 | 0.028 | 0.041 | 0.021 |
| Subject leakage (10%) | 0.016 | 0.018 | 0.019 | 0.035 | 0.140 | 0.030 | 0.051 | 0.094 | 0.047 |
| Subject leakage (20%) | 0.029 | 0.031 | 0.034 | 0.067 | 0.240 | 0.054 | 0.094 | 0.185 | 0.120 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

## Trend summary
Same ordering as Supplementary Fig. 5. Gold-standard q² is negative for attention problems in HBN and PNC; leaky feature selection and 20% subject leakage lift it above zero.

## Claims supported
C01, C02, C03, C04, C11
