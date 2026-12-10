# Supplementary Figure 14: Evaluation of leakage types in structural connectomes (HCPD DTI) using q²

- **Source**: Supplementary Figure 14, Supplementary Information (MOESM1 p. 15)
- **Caption**: "Supplementary Figure 14. Evaluation of leakage types for matrix reasoning, attention problems, and age prediction in structural connectomes using q2, related to Figure 10. The rows show different leakage types, and the columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. HCPD: Human Connectome Project Development; DTI: diffusion tensor imaging."
- **Screenshot**: supp_figure14.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = q² (unitless, scale: linear; ≈0.50–0.68 age, ≈−0.20–0.50 attention problems, ≈0.00–0.30 matrix reasoning); Y = density (scale: linear, unlabelled)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| HCPD (DTI) | 0.53 | -0.07 | 0.12 |

## Median q² per pipeline (Source Data sheet `figure_10`, HCPD DTI, ridge, 100 seeds per cell)
| leakage_type | hcpddti/Age | hcpddti/Attention problems | hcpddti/Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.534 | -0.073 | 0.115 |
| No covariate regression | 0.614 | -0.071 | 0.059 |
| No site correction | 0.540 | -0.070 | 0.131 |
| No site or covariate | 0.619 | -0.063 | 0.054 |
| Z-score phenotype (removed from paper) | 0.536 | -0.063 | 0.122 |
| Leaky z-score (removed from paper) | 0.534 | -0.073 | 0.115 |
| Leaky feature selection | 0.649 | 0.445 | 0.262 |
| Leaky site correction | 0.530 | -0.063 | 0.108 |
| Leaky covariate regression | 0.529 | -0.111 | 0.118 |
| Family leakage | 0.535 | -0.065 | 0.119 |
| Subject leakage (5%) | 0.557 | -0.012 | 0.139 |
| Subject leakage (10%) | 0.580 | 0.033 | 0.153 |
| Subject leakage (20%) | 0.613 | 0.131 | 0.175 |

## Range of Δq² across the three phenotypes
| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.057 | 0.080 |
| No site correction | 0.003 | 0.016 |
| No site or covariate | -0.061 | 0.085 |
| Z-score phenotype (removed from paper) | 0.002 | 0.009 |
| Leaky z-score (removed from paper) | -0.000 | 0.000 |
| Leaky feature selection | 0.115 | 0.517 |
| Leaky site correction | -0.007 | 0.009 |
| Leaky covariate regression | -0.039 | 0.003 |
| Family leakage | 0.001 | 0.007 |
| Subject leakage (5%) | 0.023 | 0.061 |
| Subject leakage (10%) | 0.038 | 0.106 |
| Subject leakage (20%) | 0.059 | 0.204 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

## Trend summary
Leaky feature selection gives the largest q² gains (Δq² 0.115–0.517) and subject leakage the next largest (20%: 0.059–0.204). Leaky covariate regression lowers q² for attention problems (≈−0.07 → ≈−0.11) but not for matrix reasoning.

## Claims supported
C10
