# Supplementary Figure 13: Evaluation of leakage types with q² and CPM

- **Source**: Supplementary Figure 13, Supplementary Information section S4 (MOESM1 p. 14)
- **Caption**: "Supplementary Figure 13. Evaluation of leakage types with q2 and CPM. The rows show different leakage types, and, within each dataset, the columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure13.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = q² per panel (unitless, scale: linear; each panel has its own range); Y = density (scale: linear, unlabelled)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| ABCD | 0.02 | 0.00 | 0.02 |
| HBN | 0.25 | -0.25 | 0.05 |
| HCPD | 0.37 | -0.22 | 0.04 |
| PNC | 0.12 | -0.17 | 0.05 |

## Median q² per pipeline (connectome-based predictive modeling (CPM); Source Data sheet `figure_s11`, 100 seeds per cell)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | HCPD Age | HCPD AP | HCPD MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.024 | 0.005 | 0.024 | 0.248 | -0.250 | 0.055 | 0.372 | -0.218 | 0.041 | 0.117 | -0.171 | 0.045 |
| No covariate regression | 0.022 | 0.014 | 0.032 | 0.288 | -0.110 | 0.067 | 0.495 | -0.104 | 0.082 | 0.187 | -0.096 | 0.037 |
| No site correction | 0.026 | 0.004 | 0.029 | 0.246 | -0.231 | 0.058 | 0.376 | -0.217 | 0.042 |  |  |  |
| No site or covariate | 0.025 | 0.014 | 0.037 | 0.282 | -0.096 | 0.064 | 0.499 | -0.105 | 0.085 |  |  |  |
| Z-score phenotype (removed from paper) | 0.024 | 0.005 | 0.024 | 0.249 | -0.248 | 0.057 | 0.375 | -0.203 | 0.047 | 0.118 | -0.169 | 0.047 |
| Leaky z-score (removed from paper) | 0.024 | 0.005 | 0.024 | 0.248 | -0.250 | 0.055 | 0.372 | -0.218 | 0.041 | 0.117 | -0.171 | 0.045 |
| Leaky feature selection | 0.039 | 0.020 | 0.034 | 0.304 | 0.127 | 0.051 | 0.490 | 0.159 | 0.097 | 0.232 | 0.176 | 0.097 |
| Leaky site correction | 0.022 | 0.004 | 0.023 | 0.246 | -0.248 | 0.055 | 0.370 | -0.211 | 0.040 |  |  |  |
| Leaky covariate regression | 0.024 | 0.004 | 0.022 | 0.248 | -0.258 | 0.034 | 0.371 | -0.233 | 0.021 | 0.117 | -0.182 | 0.040 |
| Family leakage | 0.024 | 0.005 | 0.024 |  |  |  | 0.373 | -0.203 | 0.045 |  |  |  |
| Subject leakage (5%) | 0.025 | 0.007 | 0.027 | 0.250 | -0.191 | 0.063 | 0.375 | -0.161 | 0.057 | 0.119 | -0.131 | 0.059 |
| Subject leakage (10%) | 0.026 | 0.009 | 0.031 | 0.253 | -0.150 | 0.069 | 0.375 | -0.125 | 0.067 | 0.121 | -0.096 | 0.069 |
| Subject leakage (20%) | 0.028 | 0.012 | 0.036 | 0.256 | -0.093 | 0.079 | 0.377 | -0.075 | 0.087 | 0.124 | -0.045 | 0.084 |

## Range of Δq² across the 12 dataset × phenotype cells
| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.008 | 0.141 |
| No site correction | -0.002 | 0.019 |
| No site or covariate | 0.001 | 0.154 |
| Z-score phenotype (removed from paper) | 0.000 | 0.014 |
| Leaky z-score (removed from paper) | -0.000 | 0.000 |
| Leaky feature selection | -0.004 | 0.377 |
| Leaky site correction | -0.002 | 0.006 |
| Leaky covariate regression | -0.021 | 0.000 |
| Family leakage | 0.000 | 0.014 |
| Subject leakage (5%) | 0.001 | 0.059 |
| Subject leakage (10%) | 0.003 | 0.100 |
| Subject leakage (20%) | 0.004 | 0.157 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

The Source Data sheet also holds two z-scoring pipelines ("Z-score phenotype", "Leaky z-score") that the published figure does not show; they were removed from the paper after review (see `../results/discrepancies.md`, D14).

## Trend summary
q² view of Supplementary Fig. 11: leaky feature selection gives the largest gains for attention problems; omitting covariate regression raises q² for attention problems in HBN, HCPD and PNC.

## Claims supported
C10
