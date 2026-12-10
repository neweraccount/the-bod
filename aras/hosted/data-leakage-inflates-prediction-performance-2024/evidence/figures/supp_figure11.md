# Supplementary Figure 11: Evaluation of leakage types with r and CPM

- **Source**: Supplementary Figure 11, Supplementary Information section S4 (MOESM1 p. 12)
- **Caption**: "Supplementary Figure 11. Evaluation of leakage types with r and CPM. The rows show different leakage types, and, within each dataset, the columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure11.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = Pearson's r per panel (unitless, scale: linear; each panel has its own range); Y = density (scale: linear, unlabelled)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| ABCD | 0.16 | 0.11 | 0.18 |
| HBN | 0.50 | -0.04 | 0.26 |
| HCPD | 0.61 | 0.03 | 0.27 |
| PNC | 0.34 | 0.03 | 0.27 |

## Median r per pipeline (connectome-based predictive modeling (CPM); Source Data sheet `figure_s11`, 100 seeds per cell)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | HCPD Age | HCPD AP | HCPD MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.161 | 0.108 | 0.181 | 0.498 | -0.036 | 0.264 | 0.610 | 0.026 | 0.270 | 0.344 | 0.030 | 0.266 |
| No covariate regression | 0.156 | 0.130 | 0.190 | 0.537 | 0.047 | 0.294 | 0.704 | 0.104 | 0.315 | 0.435 | 0.077 | 0.245 |
| No site correction | 0.166 | 0.108 | 0.186 | 0.497 | -0.026 | 0.267 | 0.614 | 0.022 | 0.271 |  |  |  |
| No site or covariate | 0.166 | 0.130 | 0.198 | 0.531 | 0.051 | 0.289 | 0.706 | 0.098 | 0.317 |  |  |  |
| Z-score phenotype (removed from paper) | 0.162 | 0.109 | 0.181 | 0.500 | -0.033 | 0.267 | 0.613 | 0.034 | 0.276 | 0.346 | 0.032 | 0.268 |
| Leaky z-score (removed from paper) | 0.161 | 0.108 | 0.181 | 0.498 | -0.036 | 0.264 | 0.610 | 0.026 | 0.270 | 0.344 | 0.030 | 0.266 |
| Leaky feature selection | 0.197 | 0.140 | 0.185 | 0.551 | 0.357 | 0.226 | 0.700 | 0.399 | 0.312 | 0.481 | 0.420 | 0.311 |
| Leaky site correction | 0.152 | 0.105 | 0.181 | 0.497 | -0.034 | 0.264 | 0.609 | 0.029 | 0.265 |  |  |  |
| Leaky covariate regression | 0.161 | 0.106 | 0.179 | 0.498 | -0.045 | 0.239 | 0.610 | 0.010 | 0.249 | 0.344 | 0.020 | 0.261 |
| Family leakage | 0.161 | 0.108 | 0.181 |  |  |  | 0.611 | 0.038 | 0.273 |  |  |  |
| Subject leakage (5%) | 0.165 | 0.114 | 0.188 | 0.501 | 0.022 | 0.275 | 0.613 | 0.082 | 0.288 | 0.347 | 0.078 | 0.283 |
| Subject leakage (10%) | 0.168 | 0.118 | 0.194 | 0.503 | 0.067 | 0.283 | 0.613 | 0.125 | 0.300 | 0.349 | 0.117 | 0.295 |
| Subject leakage (20%) | 0.171 | 0.126 | 0.204 | 0.507 | 0.133 | 0.296 | 0.615 | 0.175 | 0.323 | 0.353 | 0.177 | 0.313 |

## Range of Δr across the 12 dataset × phenotype cells
| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.021 | 0.093 |
| No site correction | -0.004 | 0.010 |
| No site or covariate | 0.005 | 0.096 |
| Z-score phenotype (removed from paper) | 0.001 | 0.008 |
| Leaky z-score (removed from paper) | -0.000 | 0.000 |
| Leaky feature selection | -0.038 | 0.393 |
| Leaky site correction | -0.009 | 0.003 |
| Leaky covariate regression | -0.025 | 0.000 |
| Family leakage | 0.000 | 0.012 |
| Subject leakage (5%) | 0.002 | 0.059 |
| Subject leakage (10%) | 0.002 | 0.103 |
| Subject leakage (20%) | 0.004 | 0.169 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

The Source Data sheet also holds two z-scoring pipelines ("Z-score phenotype", "Leaky z-score") that the published figure does not show; they were removed from the paper after review (see `../results/discrepancies.md`, D14).

## Trend summary
Gold-standard performance is lower than ridge and SVR. Leaky feature selection still gives the largest shifts for attention problems, but for HBN matrix reasoning it lowers r (Δr −0.038); subject-leakage shifts are smaller than for ridge and SVR.

## Claims supported
C10
