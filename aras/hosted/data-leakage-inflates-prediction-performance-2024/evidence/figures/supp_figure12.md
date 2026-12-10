# Supplementary Figure 12: Evaluation of leakage types with q² and SVR

- **Source**: Supplementary Figure 12, Supplementary Information section S4 (MOESM1 p. 13)
- **Caption**: "Supplementary Figure 12. Evaluation of leakage types with q2 and SVR. The rows show different leakage types, and, within each dataset, the columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure12.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = q² per panel (unitless, scale: linear; each panel has its own range); Y = density (scale: linear, unlabelled)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| ABCD | 0.04 | -0.09 | 0.06 |
| HBN | 0.56 | -0.15 | 0.10 |
| HCPD | 0.64 | -0.11 | 0.08 |
| PNC | 0.39 | -0.13 | 0.05 |

## Median q² per pipeline (support vector regression (SVR); Source Data sheet `figure_s10`, 100 seeds per cell)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | HCPD Age | HCPD AP | HCPD MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.035 | -0.089 | 0.060 | 0.560 | -0.147 | 0.101 | 0.635 | -0.113 | 0.083 | 0.395 | -0.135 | 0.047 |
| No covariate regression | 0.052 | -0.077 | 0.056 | 0.607 | -0.162 | 0.120 | 0.739 | -0.113 | 0.095 | 0.458 | -0.150 | 0.050 |
| No site correction | 0.031 | -0.084 | 0.071 | 0.562 | -0.146 | 0.110 | 0.641 | -0.114 | 0.090 |  |  |  |
| No site or covariate | 0.012 | -0.072 | 0.069 | 0.614 | -0.163 | 0.115 | 0.739 | -0.115 | 0.113 |  |  |  |
| Z-score phenotype (removed from paper) | 0.029 | -0.090 | 0.047 | 0.556 | -0.134 | 0.108 | 0.632 | -0.105 | 0.093 | 0.395 | -0.129 | 0.056 |
| Leaky z-score (removed from paper) | 0.028 | -0.091 | 0.046 | 0.556 | -0.136 | 0.106 | 0.630 | -0.115 | 0.086 | 0.394 | -0.133 | 0.054 |
| Leaky feature selection | 0.063 | -0.097 | 0.069 | 0.607 | 0.235 | 0.121 | 0.683 | 0.219 | 0.218 | 0.495 | 0.195 | 0.214 |
| Leaky site correction | 0.028 | -0.092 | 0.058 | 0.560 | -0.147 | 0.096 | 0.638 | -0.112 | 0.072 |  |  |  |
| Leaky covariate regression | 0.035 | -0.091 | 0.058 | 0.551 | -0.165 | 0.028 | 0.616 | -0.151 | 0.032 | 0.394 | -0.156 | 0.032 |
| Family leakage | 0.037 | -0.088 | 0.061 |  |  |  | 0.637 | -0.097 | 0.090 |  |  |  |
| Subject leakage (5%) | 0.092 | 0.014 | 0.084 | 0.591 | -0.051 | 0.173 | 0.664 | -0.021 | 0.155 | 0.441 | -0.052 | 0.122 |
| Subject leakage (10%) | 0.152 | 0.086 | 0.155 | 0.625 | 0.026 | 0.233 | 0.690 | 0.055 | 0.219 | 0.483 | 0.034 | 0.186 |
| Subject leakage (20%) | 0.277 | 0.211 | 0.273 | 0.679 | 0.166 | 0.349 | 0.737 | 0.189 | 0.332 | 0.558 | 0.172 | 0.301 |

## Range of Δq² across the 12 dataset × phenotype cells
| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.015 | 0.104 |
| No site correction | -0.004 | 0.012 |
| No site or covariate | -0.023 | 0.104 |
| Z-score phenotype (removed from paper) | -0.013 | 0.014 |
| Leaky z-score (removed from paper) | -0.014 | 0.011 |
| Leaky feature selection | -0.009 | 0.382 |
| Leaky site correction | -0.011 | 0.003 |
| Leaky covariate regression | -0.072 | -0.000 |
| Family leakage | 0.001 | 0.017 |
| Subject leakage (5%) | 0.024 | 0.103 |
| Subject leakage (10%) | 0.055 | 0.175 |
| Subject leakage (20%) | 0.102 | 0.313 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

The Source Data sheet also holds two z-scoring pipelines ("Z-score phenotype", "Leaky z-score") that the published figure does not show; they were removed from the paper after review (see `../results/discrepancies.md`, D14).

## Trend summary
q² view of Supplementary Fig. 10: subject leakage gives the largest q² gains (20%: Δq² 0.102–0.313); leaky feature selection gives a slightly negative Δq² for ABCD attention problems (−0.009).

## Claims supported
C10
