# Supplementary Figure 10: Evaluation of leakage types with r and SVR

- **Source**: Supplementary Figure 10, Supplementary Information section S4 (MOESM1 p. 11)
- **Caption**: "Supplementary Figure 10. Evaluation of leakage types with r and SVR. The rows show different leakage types, and, within each dataset, the columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure10.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = Pearson's r per panel (unitless, scale: linear; each panel has its own range); Y = density (scale: linear, unlabelled)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| ABCD | 0.24 | 0.12 | 0.25 |
| HBN | 0.75 | 0.01 | 0.34 |
| HCPD | 0.80 | 0.00 | 0.31 |
| PNC | 0.63 | 0.01 | 0.27 |

## Median r per pipeline (support vector regression (SVR); Source Data sheet `figure_s10`, 100 seeds per cell)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | HCPD Age | HCPD AP | HCPD MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.240 | 0.123 | 0.250 | 0.752 | 0.009 | 0.337 | 0.802 | 0.001 | 0.310 | 0.631 | 0.014 | 0.270 |
| No covariate regression | 0.243 | 0.158 | 0.245 | 0.781 | 0.035 | 0.377 | 0.861 | 0.095 | 0.349 | 0.677 | 0.036 | 0.291 |
| No site correction | 0.248 | 0.132 | 0.270 | 0.754 | 0.007 | 0.351 | 0.806 | 0.003 | 0.321 |  |  |  |
| No site or covariate | 0.250 | 0.165 | 0.267 | 0.785 | 0.035 | 0.372 | 0.861 | 0.090 | 0.365 |  |  |  |
| Z-score phenotype (removed from paper) | 0.249 | 0.135 | 0.236 | 0.751 | 0.011 | 0.339 | 0.801 | 0.008 | 0.320 | 0.632 | 0.017 | 0.273 |
| Leaky z-score (removed from paper) | 0.249 | 0.134 | 0.235 | 0.750 | 0.010 | 0.337 | 0.800 | -0.002 | 0.312 | 0.632 | 0.014 | 0.271 |
| Leaky feature selection | 0.278 | 0.155 | 0.268 | 0.783 | 0.489 | 0.381 | 0.831 | 0.483 | 0.472 | 0.709 | 0.444 | 0.463 |
| Leaky site correction | 0.228 | 0.117 | 0.248 | 0.752 | 0.010 | 0.330 | 0.803 | 0.005 | 0.299 |  |  |  |
| Leaky covariate regression | 0.239 | 0.116 | 0.246 | 0.746 | -0.011 | 0.254 | 0.788 | -0.040 | 0.253 | 0.630 | -0.008 | 0.251 |
| Family leakage | 0.243 | 0.124 | 0.252 |  |  |  | 0.803 | 0.021 | 0.318 |  |  |  |
| Subject leakage (5%) | 0.331 | 0.229 | 0.320 | 0.772 | 0.173 | 0.425 | 0.819 | 0.163 | 0.404 | 0.667 | 0.162 | 0.370 |
| Subject leakage (10%) | 0.401 | 0.333 | 0.413 | 0.793 | 0.282 | 0.489 | 0.834 | 0.292 | 0.474 | 0.696 | 0.283 | 0.442 |
| Subject leakage (20%) | 0.528 | 0.475 | 0.532 | 0.826 | 0.439 | 0.593 | 0.861 | 0.449 | 0.578 | 0.748 | 0.437 | 0.553 |

## Range of Δr across the 12 dataset × phenotype cells
| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.005 | 0.094 |
| No site correction | -0.003 | 0.021 |
| No site or covariate | 0.009 | 0.089 |
| Z-score phenotype (removed from paper) | -0.014 | 0.012 |
| Leaky z-score (removed from paper) | -0.015 | 0.011 |
| Leaky feature selection | 0.018 | 0.481 |
| Leaky site correction | -0.012 | 0.004 |
| Leaky covariate regression | -0.084 | -0.001 |
| Family leakage | 0.001 | 0.020 |
| Subject leakage (5%) | 0.017 | 0.164 |
| Subject leakage (10%) | 0.033 | 0.290 |
| Subject leakage (20%) | 0.059 | 0.447 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

The Source Data sheet also holds two z-scoring pipelines ("Z-score phenotype", "Leaky z-score") that the published figure does not show; they were removed from the paper after review (see `../results/discrepancies.md`, D14).

## Trend summary
Same qualitative pattern as ridge. Subject-leakage shifts are larger for SVR than for ridge (20%: Δr 0.059–0.447 here vs 0.039–0.291 for ridge in Supplementary Fig. 5 / Fig. 5) and exceed the feature-leakage shift in many cells (e.g. every ABCD cell); leaky feature selection still gives the single largest shift (HBN attention problems).

## Claims supported
C10
