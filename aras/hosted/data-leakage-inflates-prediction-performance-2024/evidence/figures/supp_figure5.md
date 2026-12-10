# Supplementary Figure 5: Summary of leakage types in ABCD, HBN and PNC (Pearson's r, ridge)

- **Source**: Supplementary Figure 5, Supplementary Information section S4 (MOESM1 p. 6)
- **Caption**: "Supplementary Figure 5. Summary of leakage types in additional three datasets (ABCD, HBN, PNC), related to Figure 7. The rows show different leakage types, and, within each dataset, the columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure5.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed gold-standard medians); the tables below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high (printed labels are small but legible at 200 dpi; the tables are exact)
- **Plot kind**: histogram (kernel-density style), one row per pipeline, one column per dataset × phenotype
- **Axes**: X = Pearson's r per panel (unitless, scale: linear; each panel has its own range); Y = density (scale: linear, unlabelled)

## Printed labels (gold standard medians, as printed in the panels)
| Dataset | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| ABCD | 0.25 | 0.13 | 0.25 |
| HBN | 0.76 | -0.01 | 0.29 |
| PNC | 0.64 | 0.02 | 0.27 |

## Median r per pipeline (Source Data sheet `figure_s1`, ridge, 100 seeds per cell)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.254 | 0.126 | 0.248 | 0.758 | -0.012 | 0.291 | 0.642 | 0.017 | 0.270 |
| No covariate regression | 0.246 | 0.165 | 0.254 | 0.765 | 0.033 | 0.341 | 0.679 | 0.036 | 0.291 |
| No site correction | 0.264 | 0.135 | 0.272 | 0.757 | -0.007 | 0.297 |  |  |  |
| No site or covariate | 0.258 | 0.171 | 0.274 | 0.766 | 0.039 | 0.340 |  |  |  |
| Leaky feature selection | 0.298 | 0.191 | 0.280 | 0.780 | 0.511 | 0.384 | 0.729 | 0.451 | 0.476 |
| Leaky site correction | 0.245 | 0.119 | 0.243 | 0.758 | -0.009 | 0.286 |  |  |  |
| Leaky covariate regression | 0.253 | 0.116 | 0.242 | 0.749 | -0.032 | 0.227 | 0.640 | -0.014 | 0.223 |
| Family leakage | 0.256 | 0.127 | 0.249 |  |  |  |  |  |  |
| Subject leakage (5%) | 0.269 | 0.147 | 0.265 | 0.771 | 0.088 | 0.317 | 0.664 | 0.094 | 0.313 |
| Subject leakage (10%) | 0.282 | 0.166 | 0.280 | 0.782 | 0.167 | 0.338 | 0.681 | 0.168 | 0.350 |
| Subject leakage (20%) | 0.303 | 0.195 | 0.303 | 0.802 | 0.279 | 0.371 | 0.713 | 0.285 | 0.433 |

## Δr = median(pipeline) − median(gold standard)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | -0.008 | 0.039 | 0.007 | 0.007 | 0.045 | 0.050 | 0.037 | 0.019 | 0.020 |
| No site correction | 0.010 | 0.009 | 0.024 | -0.001 | 0.005 | 0.006 |  |  |  |
| No site or covariate | 0.004 | 0.045 | 0.026 | 0.008 | 0.051 | 0.049 |  |  |  |
| Leaky feature selection | 0.044 | 0.064 | 0.032 | 0.022 | 0.523 | 0.093 | 0.087 | 0.434 | 0.205 |
| Leaky site correction | -0.009 | -0.007 | -0.004 | 0.000 | 0.003 | -0.005 |  |  |  |
| Leaky covariate regression | -0.001 | -0.010 | -0.005 | -0.009 | -0.020 | -0.064 | -0.002 | -0.031 | -0.047 |
| Family leakage | 0.002 | 0.001 | 0.001 |  |  |  |  |  |  |
| Subject leakage (5%) | 0.015 | 0.020 | 0.017 | 0.013 | 0.100 | 0.026 | 0.022 | 0.077 | 0.043 |
| Subject leakage (10%) | 0.028 | 0.040 | 0.032 | 0.023 | 0.179 | 0.047 | 0.039 | 0.151 | 0.080 |
| Subject leakage (20%) | 0.048 | 0.068 | 0.056 | 0.044 | 0.291 | 0.080 | 0.071 | 0.268 | 0.162 |

AP = attention problems, MR = matrix reasoning. Blank cells: pipeline not available (no site field in PNC; no family information in HBN or PNC). All values are ARA-computed from the Source Data (see `../results/source_data_check.md`).

## Trend summary
The same ordering as in HCPD: leaky feature selection and subject leakage shift distributions right, leaky covariate regression shifts them left, and leaky site correction and family leakage stay on the gold-standard bar. In ABCD every distribution is narrow and every shift is small, including feature leakage (Δr 0.032–0.064); in HBN and PNC the feature-leakage shift for attention problems is large (Δr 0.523 and 0.434).

## Claims supported
C01, C02, C03, C04, C06, C09, C11
