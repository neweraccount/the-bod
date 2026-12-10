# Source Data recomputation (ARA-authored)

Produced by `source_data_check.py` from the paper's Source Data workbook (sheet names in each heading). Values are medians over the 100 cross-validation seeds unless stated; deltas are median(leaky) - median(gold standard). These are ARA-computed numbers, not numbers printed in the paper.

## Fig. 2 (sheet `figure_2`, HCPD): median r and q2 per pipeline; seeds per cell: [100]

| pheno | leakage_type | r | q2 |
|---|---|---|---|
| Age | Gold standard | 0.798 | 0.629 |
| Age | No covariate regression | 0.861 | 0.741 |
| Age | No site correction | 0.801 | 0.633 |
| Age | No site or covariate | 0.862 | 0.742 |
| Attention problems | Gold standard | 0.014 | -0.128 |
| Attention problems | No covariate regression | 0.061 | -0.204 |
| Attention problems | No site correction | 0.013 | -0.122 |
| Attention problems | No site or covariate | 0.058 | -0.207 |
| Matrix reasoning | Gold standard | 0.296 | 0.078 |
| Matrix reasoning | No covariate regression | 0.346 | 0.086 |
| Matrix reasoning | No site correction | 0.304 | 0.084 |
| Matrix reasoning | No site or covariate | 0.366 | 0.102 |

## Fig. 3 (sheet `figure_3`, HCPD): median r and q2 per pipeline; seeds per cell: [100]

| pheno | leakage_type | r | q2 |
|---|---|---|---|
| Age | Gold standard | 0.798 | 0.629 |
| Age | Leaky feature selection | 0.829 | 0.684 |
| Attention problems | Gold standard | 0.014 | -0.128 |
| Attention problems | Leaky feature selection | 0.484 | 0.223 |
| Matrix reasoning | Gold standard | 0.296 | 0.078 |
| Matrix reasoning | Leaky feature selection | 0.467 | 0.210 |

## Fig. 4 (sheet `figure_4`, HCPD): median r and q2 per pipeline; seeds per cell: [100]

| pheno | leakage_type | r | q2 |
|---|---|---|---|
| Age | Gold standard | 0.798 | 0.629 |
| Age | Leaky covariate regression | 0.777 | 0.604 |
| Age | Leaky site correction | 0.799 | 0.630 |
| Attention problems | Gold standard | 0.014 | -0.128 |
| Attention problems | Leaky covariate regression | -0.046 | -0.298 |
| Attention problems | Leaky site correction | 0.018 | -0.118 |
| Matrix reasoning | Gold standard | 0.296 | 0.078 |
| Matrix reasoning | Leaky covariate regression | 0.204 | -0.001 |
| Matrix reasoning | Leaky site correction | 0.283 | 0.067 |

## Fig. 5 (sheet `figure_5`, HCPD): median r and q2 per pipeline; seeds per cell: [100]

| pheno | leakage_type | r | q2 |
|---|---|---|---|
| Age | Family leakage | 0.798 | 0.629 |
| Age | Gold standard | 0.798 | 0.629 |
| Age | Subject leakage (10%) | 0.817 | 0.663 |
| Age | Subject leakage (20%) | 0.837 | 0.697 |
| Age | Subject leakage (5%) | 0.807 | 0.644 |
| Attention problems | Family leakage | 0.033 | -0.123 |
| Attention problems | Gold standard | 0.014 | -0.128 |
| Attention problems | Subject leakage (10%) | 0.186 | -0.023 |
| Attention problems | Subject leakage (20%) | 0.290 | 0.060 |
| Attention problems | Subject leakage (5%) | 0.110 | -0.065 |
| Matrix reasoning | Family leakage | 0.297 | 0.079 |
| Matrix reasoning | Gold standard | 0.296 | 0.078 |
| Matrix reasoning | Subject leakage (10%) | 0.378 | 0.141 |
| Matrix reasoning | Subject leakage (20%) | 0.435 | 0.189 |
| Matrix reasoning | Subject leakage (5%) | 0.342 | 0.112 |

## All datasets, ridge, median r (sheet `figure_s1`; used for Figs. 2-5, 7, Supp. Figs. 1, 5, 6)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.254 | 0.126 | 0.248 | 0.758 | -0.012 | 0.291 | 0.798 | 0.014 | 0.296 | 0.642 | 0.017 | 0.270 |
| No covariate regression | 0.246 | 0.165 | 0.254 | 0.765 | 0.033 | 0.341 | 0.861 | 0.061 | 0.346 | 0.679 | 0.036 | 0.291 |
| No site correction | 0.264 | 0.135 | 0.272 | 0.757 | -0.007 | 0.297 | 0.801 | 0.013 | 0.304 |  |  |  |
| No site or covariate | 0.258 | 0.171 | 0.274 | 0.766 | 0.039 | 0.340 | 0.862 | 0.058 | 0.366 |  |  |  |
| Leaky feature selection | 0.298 | 0.191 | 0.280 | 0.780 | 0.511 | 0.384 | 0.829 | 0.484 | 0.467 | 0.729 | 0.451 | 0.476 |
| Leaky site correction | 0.245 | 0.119 | 0.243 | 0.758 | -0.009 | 0.286 | 0.799 | 0.018 | 0.283 |  |  |  |
| Leaky covariate regression | 0.253 | 0.116 | 0.242 | 0.749 | -0.032 | 0.227 | 0.777 | -0.046 | 0.204 | 0.640 | -0.014 | 0.223 |
| Family leakage | 0.256 | 0.127 | 0.249 |  |  |  | 0.798 | 0.033 | 0.297 |  |  |  |
| Subject leakage (5%) | 0.269 | 0.147 | 0.265 | 0.771 | 0.088 | 0.317 | 0.807 | 0.110 | 0.342 | 0.664 | 0.094 | 0.313 |
| Subject leakage (10%) | 0.282 | 0.166 | 0.280 | 0.782 | 0.167 | 0.338 | 0.817 | 0.186 | 0.378 | 0.681 | 0.168 | 0.350 |
| Subject leakage (20%) | 0.303 | 0.195 | 0.303 | 0.802 | 0.279 | 0.371 | 0.837 | 0.290 | 0.435 | 0.713 | 0.285 | 0.433 |

### Delta r = median(leaky) - median(gold), ridge, all datasets

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | -0.008 | 0.039 | 0.007 | 0.007 | 0.045 | 0.050 | 0.063 | 0.047 | 0.050 | 0.037 | 0.019 | 0.020 |
| No site correction | 0.010 | 0.009 | 0.024 | -0.001 | 0.005 | 0.006 | 0.003 | -0.001 | 0.008 |  |  |  |
| No site or covariate | 0.004 | 0.045 | 0.026 | 0.008 | 0.051 | 0.049 | 0.064 | 0.044 | 0.070 |  |  |  |
| Leaky feature selection | 0.044 | 0.064 | 0.032 | 0.022 | 0.523 | 0.093 | 0.031 | 0.470 | 0.171 | 0.087 | 0.434 | 0.205 |
| Leaky site correction | -0.009 | -0.007 | -0.004 | 0.000 | 0.003 | -0.005 | 0.001 | 0.004 | -0.013 |  |  |  |
| Leaky covariate regression | -0.001 | -0.010 | -0.005 | -0.009 | -0.020 | -0.064 | -0.021 | -0.061 | -0.092 | -0.002 | -0.031 | -0.047 |
| Family leakage | 0.002 | 0.001 | 0.001 |  |  |  | 0.000 | 0.018 | 0.001 |  |  |  |
| Subject leakage (5%) | 0.015 | 0.020 | 0.017 | 0.013 | 0.100 | 0.026 | 0.009 | 0.095 | 0.046 | 0.022 | 0.077 | 0.043 |
| Subject leakage (10%) | 0.028 | 0.040 | 0.032 | 0.023 | 0.179 | 0.047 | 0.019 | 0.172 | 0.082 | 0.039 | 0.151 | 0.080 |
| Subject leakage (20%) | 0.048 | 0.068 | 0.056 | 0.044 | 0.291 | 0.080 | 0.039 | 0.276 | 0.139 | 0.071 | 0.268 | 0.162 |

### Range of delta r across dataset x phenotype cells (min / max), ridge

| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.008 | 0.063 |
| No site correction | -0.001 | 0.024 |
| No site or covariate | 0.004 | 0.070 |
| Leaky feature selection | 0.022 | 0.523 |
| Leaky site correction | -0.013 | 0.004 |
| Leaky covariate regression | -0.092 | -0.001 |
| Family leakage | 0.000 | 0.018 |
| Subject leakage (5%) | 0.009 | 0.100 |
| Subject leakage (10%) | 0.019 | 0.179 |
| Subject leakage (20%) | 0.039 | 0.291 |

### Same range excluding HCPD (ABCD, HBN, PNC only), ridge

| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.008 | 0.050 |
| No site correction | -0.001 | 0.024 |
| No site or covariate | 0.004 | 0.051 |
| Leaky feature selection | 0.022 | 0.523 |
| Leaky site correction | -0.009 | 0.003 |
| Leaky covariate regression | -0.064 | -0.001 |
| Family leakage | 0.001 | 0.002 |
| Subject leakage (5%) | 0.013 | 0.100 |
| Subject leakage (10%) | 0.023 | 0.179 |
| Subject leakage (20%) | 0.044 | 0.291 |

## All datasets, ridge, median q2 (sheet `figure_s1`; used for Figs. 2-5, 7, Supp. Figs. 1, 5, 6)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 0.063 | 0.002 | 0.057 | 0.574 | -0.212 | 0.083 | 0.629 | -0.128 | 0.078 | 0.412 | -0.151 | 0.055 |
| No covariate regression | 0.059 | 0.020 | 0.062 | 0.585 | -0.174 | 0.083 | 0.741 | -0.204 | 0.086 | 0.461 | -0.174 | 0.037 |
| No site correction | 0.069 | 0.006 | 0.072 | 0.572 | -0.207 | 0.087 | 0.633 | -0.122 | 0.084 |  |  |  |
| No site or covariate | 0.065 | 0.022 | 0.073 | 0.586 | -0.165 | 0.078 | 0.742 | -0.207 | 0.102 |  |  |  |
| Leaky feature selection | 0.089 | 0.035 | 0.078 | 0.608 | 0.260 | 0.135 | 0.684 | 0.223 | 0.210 | 0.531 | 0.202 | 0.207 |
| Leaky site correction | 0.058 | -0.001 | 0.054 | 0.574 | -0.211 | 0.080 | 0.630 | -0.118 | 0.067 |  |  |  |
| Leaky covariate regression | 0.063 | -0.003 | 0.053 | 0.561 | -0.244 | 0.040 | 0.604 | -0.298 | -0.001 | 0.409 | -0.214 | -0.010 |
| Family leakage | 0.064 | 0.003 | 0.058 |  |  |  | 0.629 | -0.123 | 0.079 |  |  |  |
| Subject leakage (5%) | 0.072 | 0.011 | 0.067 | 0.594 | -0.136 | 0.100 | 0.644 | -0.065 | 0.112 | 0.441 | -0.110 | 0.076 |
| Subject leakage (10%) | 0.079 | 0.020 | 0.076 | 0.609 | -0.071 | 0.114 | 0.663 | -0.023 | 0.141 | 0.464 | -0.057 | 0.102 |
| Subject leakage (20%) | 0.092 | 0.034 | 0.091 | 0.641 | 0.028 | 0.137 | 0.697 | 0.060 | 0.189 | 0.507 | 0.034 | 0.175 |

### Delta q2 = median(leaky) - median(gold), ridge, all datasets

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | -0.004 | 0.017 | 0.005 | 0.010 | 0.038 | -0.000 | 0.112 | -0.076 | 0.008 | 0.049 | -0.023 | -0.019 |
| No site correction | 0.006 | 0.004 | 0.015 | -0.002 | 0.005 | 0.004 | 0.004 | 0.006 | 0.006 |  |  |  |
| No site or covariate | 0.002 | 0.020 | 0.016 | 0.011 | 0.047 | -0.006 | 0.114 | -0.079 | 0.025 |  |  |  |
| Leaky feature selection | 0.026 | 0.033 | 0.021 | 0.033 | 0.472 | 0.051 | 0.055 | 0.351 | 0.132 | 0.119 | 0.353 | 0.152 |
| Leaky site correction | -0.005 | -0.003 | -0.003 | 0.000 | 0.001 | -0.003 | 0.001 | 0.010 | -0.010 |  |  |  |
| Leaky covariate regression | -0.000 | -0.005 | -0.004 | -0.013 | -0.032 | -0.043 | -0.025 | -0.170 | -0.079 | -0.003 | -0.062 | -0.065 |
| Family leakage | 0.001 | 0.000 | 0.001 |  |  |  | 0.000 | 0.005 | 0.001 |  |  |  |
| Subject leakage (5%) | 0.009 | 0.009 | 0.010 | 0.020 | 0.075 | 0.016 | 0.015 | 0.063 | 0.034 | 0.028 | 0.041 | 0.021 |
| Subject leakage (10%) | 0.016 | 0.018 | 0.019 | 0.035 | 0.140 | 0.030 | 0.034 | 0.105 | 0.063 | 0.051 | 0.094 | 0.047 |
| Subject leakage (20%) | 0.029 | 0.031 | 0.034 | 0.067 | 0.240 | 0.054 | 0.068 | 0.188 | 0.112 | 0.094 | 0.185 | 0.120 |

### Range of delta q2 across dataset x phenotype cells (min / max), ridge

| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.076 | 0.112 |
| No site correction | -0.002 | 0.015 |
| No site or covariate | -0.079 | 0.114 |
| Leaky feature selection | 0.021 | 0.472 |
| Leaky site correction | -0.010 | 0.010 |
| Leaky covariate regression | -0.170 | -0.000 |
| Family leakage | 0.000 | 0.005 |
| Subject leakage (5%) | 0.009 | 0.075 |
| Subject leakage (10%) | 0.016 | 0.140 |
| Subject leakage (20%) | 0.029 | 0.240 |

### Same range excluding HCPD (ABCD, HBN, PNC only), ridge

| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.023 | 0.049 |
| No site correction | -0.002 | 0.015 |
| No site or covariate | -0.006 | 0.047 |
| Leaky feature selection | 0.021 | 0.472 |
| Leaky site correction | -0.005 | 0.001 |
| Leaky covariate regression | -0.065 | -0.000 |
| Family leakage | 0.000 | 0.001 |
| Subject leakage (5%) | 0.009 | 0.075 |
| Subject leakage (10%) | 0.016 | 0.140 |
| Subject leakage (20%) | 0.029 | 0.240 |

## SVR, median r (sheet `figure_s10`; Supp. Figs. 10-13)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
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

### SVR: range of delta r across dataset x phenotype cells (min / max)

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

## SVR, median q2 (sheet `figure_s10`; Supp. Figs. 10-13)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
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

### SVR: range of delta q2 across dataset x phenotype cells (min / max)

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

## CPM, median r (sheet `figure_s11`; Supp. Figs. 10-13)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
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

### CPM: range of delta r across dataset x phenotype cells (min / max)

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

## CPM, median q2 (sheet `figure_s11`; Supp. Figs. 10-13)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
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

### CPM: range of delta q2 across dataset x phenotype cells (min / max)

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

## Structural connectome (HCPD DTI), ridge, median r (sheet `figure_10`; Fig. 10 / Supp. Fig. 14)

| leakage_type | hcpddti/Age | hcpddti/Attention problems | hcpddti/Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.731 | 0.107 | 0.341 |
| No covariate regression | 0.784 | 0.111 | 0.271 |
| No site correction | 0.735 | 0.088 | 0.366 |
| No site or covariate | 0.788 | 0.112 | 0.279 |
| Z-score phenotype (removed from paper) | 0.733 | 0.113 | 0.351 |
| Leaky z-score (removed from paper) | 0.731 | 0.107 | 0.341 |
| Leaky feature selection | 0.806 | 0.675 | 0.515 |
| Leaky site correction | 0.729 | 0.100 | 0.332 |
| Leaky covariate regression | 0.728 | 0.068 | 0.345 |
| Family leakage | 0.732 | 0.111 | 0.347 |
| Subject leakage (5%) | 0.748 | 0.190 | 0.376 |
| Subject leakage (10%) | 0.762 | 0.258 | 0.394 |
| Subject leakage (20%) | 0.785 | 0.374 | 0.423 |

### DTI: range of delta r across phenotypes (min / max)

| leakage_type | min | max |
|---|---|---|
| No covariate regression | -0.070 | 0.053 |
| No site correction | -0.018 | 0.025 |
| No site or covariate | -0.062 | 0.057 |
| Z-score phenotype (removed from paper) | 0.002 | 0.009 |
| Leaky z-score (removed from paper) | -0.000 | 0.000 |
| Leaky feature selection | 0.075 | 0.568 |
| Leaky site correction | -0.009 | -0.002 |
| Leaky covariate regression | -0.039 | 0.004 |
| Family leakage | 0.001 | 0.006 |
| Subject leakage (5%) | 0.017 | 0.083 |
| Subject leakage (10%) | 0.031 | 0.151 |
| Subject leakage (20%) | 0.054 | 0.267 |

## Structural connectome (HCPD DTI), ridge, median q2 (sheet `figure_10`; Fig. 10 / Supp. Fig. 14)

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

### DTI: range of delta q2 across phenotypes (min / max)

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

## Fig. 6 (sheet `figure_6`, ABCD twins, ridge): median r and number of seeds

| pheno | median/Gold standard | median/Twin leakage | count/Gold standard | count/Twin leakage |
|---|---|---|---|---|
| Age | 0.164 | 0.208 | 100 | 100 |
| Attention problems | 0.036 | 0.057 | 100 | 100 |
| Matrix reasoning | 0.146 | 0.161 | 100 | 100 |

### Fig. 6 delta r (twin leakage - gold standard)

| pheno | delta_r |
|---|---|
| Age | 0.044 |
| Attention problems | 0.021 |
| Matrix reasoning | 0.015 |

## Supp. Figs. 2-3 (sheet `figure_s2`, ABCD twins): median r by phenotype x model

| pheno | model_type | no_leakage_median_r | twin_leakage_median_r | delta_r |
|---|---|---|---|---|
| age | cpm | 0.161 | 0.194 | 0.033 |
| age | rf | 0.083 | 0.100 | 0.017 |
| age | ridge | 0.164 | 0.208 | 0.044 |
| age | svr | 0.186 | 0.241 | 0.055 |
| attn | cpm | 0.074 | 0.087 | 0.014 |
| attn | rf | 0.055 | 0.056 | 0.001 |
| attn | ridge | 0.036 | 0.057 | 0.021 |
| attn | svr | 0.058 | 0.084 | 0.026 |
| cbcl_scr_syn_aggressive_r | cpm | 0.022 | 0.048 | 0.026 |
| cbcl_scr_syn_aggressive_r | rf | 0.026 | 0.027 | 0.001 |
| cbcl_scr_syn_aggressive_r | ridge | -0.043 | -0.005 | 0.038 |
| cbcl_scr_syn_aggressive_r | svr | -0.041 | 0.005 | 0.045 |
| cbcl_scr_syn_anxdep_r | cpm | -0.037 | -0.012 | 0.025 |
| cbcl_scr_syn_anxdep_r | rf | -0.001 | 0.001 | 0.001 |
| cbcl_scr_syn_anxdep_r | ridge | -0.015 | 0.020 | 0.036 |
| cbcl_scr_syn_anxdep_r | svr | -0.033 | 0.008 | 0.041 |
| cbcl_scr_syn_external_r | cpm | 0.057 | 0.081 | 0.024 |
| cbcl_scr_syn_external_r | rf | 0.021 | 0.023 | 0.002 |
| cbcl_scr_syn_external_r | ridge | -0.005 | 0.034 | 0.039 |
| cbcl_scr_syn_external_r | svr | -0.001 | 0.041 | 0.043 |
| cbcl_scr_syn_internal_r | cpm | 0.025 | 0.047 | 0.022 |
| cbcl_scr_syn_internal_r | rf | 0.024 | 0.030 | 0.006 |
| cbcl_scr_syn_internal_r | ridge | -0.038 | 0.003 | 0.041 |
| cbcl_scr_syn_internal_r | svr | -0.043 | 0.005 | 0.049 |
| mr | cpm | 0.123 | 0.139 | 0.015 |
| mr | rf | 0.081 | 0.089 | 0.007 |
| mr | ridge | 0.146 | 0.161 | 0.015 |
| mr | svr | 0.150 | 0.170 | 0.019 |

## Supp. Fig. 3 phenotype similarity (data/pheno_similarity.csv; MAE ratio = all_twin_mae / all_other_mae, as in make_plots.ipynb)

| pheno | all_twin_mae | all_other_mae | mae_ratio |
|---|---|---|---|
| cbcl_scr_syn_anxdep_r | 2.016 | 2.731 | 0.738 |
| cbcl_scr_syn_internal_r | 3.297 | 4.948 | 0.666 |
| cbcl_scr_syn_external_r | 2.870 | 4.623 | 0.621 |
| cbcl_scr_syn_aggressive_r | 2.279 | 3.525 | 0.646 |
| age | 0.009 | 0.677 | 0.013 |
| mr | 3.112 | 3.926 | 0.793 |
| attn | 2.121 | 2.846 | 0.745 |

## Supp. Fig. 4 (sheet `figure_s4`, ABCD family-percentage simulation, ridge); seeds = 100

| pheno | family_percentage | median_no_leakage | median_family_leakage | p2.5_no_leakage | p2.5_family_leakage | p97.5_no_leakage | p97.5_family_leakage | delta_median |
|---|---|---|---|---|---|---|---|---|
| age | 0.300 | 0.245 | 0.246 | 0.236 | 0.235 | 0.250 | 0.254 | 0.001 |
| age | 0.400 | 0.210 | 0.214 | 0.199 | 0.202 | 0.223 | 0.223 | 0.004 |
| age | 0.500 | 0.203 | 0.207 | 0.186 | 0.191 | 0.217 | 0.217 | 0.004 |
| age | 0.600 | 0.199 | 0.204 | 0.184 | 0.190 | 0.214 | 0.219 | 0.005 |
| age | 0.700 | 0.188 | 0.193 | 0.164 | 0.175 | 0.207 | 0.208 | 0.005 |
| age | 0.800 | 0.196 | 0.199 | 0.166 | 0.172 | 0.215 | 0.220 | 0.003 |
| age | 0.900 | 0.214 | 0.218 | 0.182 | 0.193 | 0.230 | 0.245 | 0.005 |
| age | 1.000 | 0.222 | 0.229 | 0.187 | 0.201 | 0.245 | 0.251 | 0.007 |
| attn | 0.300 | 0.128 | 0.128 | 0.118 | 0.114 | 0.140 | 0.140 | -0.000 |
| attn | 0.400 | 0.130 | 0.130 | 0.117 | 0.116 | 0.141 | 0.143 | -0.000 |
| attn | 0.500 | 0.125 | 0.126 | 0.107 | 0.111 | 0.139 | 0.139 | 0.001 |
| attn | 0.600 | 0.109 | 0.111 | 0.081 | 0.083 | 0.126 | 0.129 | 0.001 |
| attn | 0.700 | 0.090 | 0.098 | 0.069 | 0.073 | 0.117 | 0.121 | 0.008 |
| attn | 0.800 | 0.064 | 0.073 | 0.040 | 0.045 | 0.092 | 0.104 | 0.008 |
| attn | 0.900 | 0.036 | 0.048 | 0.006 | 0.014 | 0.062 | 0.072 | 0.012 |
| attn | 1.000 | 0.051 | 0.057 | 0.022 | 0.028 | 0.077 | 0.089 | 0.007 |
| mr | 0.300 | 0.242 | 0.242 | 0.231 | 0.231 | 0.250 | 0.251 | -0.000 |
| mr | 0.400 | 0.223 | 0.224 | 0.209 | 0.213 | 0.238 | 0.236 | 0.001 |
| mr | 0.500 | 0.203 | 0.205 | 0.188 | 0.192 | 0.217 | 0.219 | 0.002 |
| mr | 0.600 | 0.181 | 0.185 | 0.163 | 0.172 | 0.196 | 0.198 | 0.003 |
| mr | 0.700 | 0.176 | 0.178 | 0.148 | 0.157 | 0.191 | 0.197 | 0.003 |
| mr | 0.800 | 0.178 | 0.185 | 0.157 | 0.157 | 0.199 | 0.208 | 0.008 |
| mr | 0.900 | 0.175 | 0.182 | 0.149 | 0.147 | 0.199 | 0.205 | 0.007 |
| mr | 1.000 | 0.183 | 0.186 | 0.157 | 0.160 | 0.209 | 0.211 | 0.003 |

## Fig. 7 (sheet `figure_7`): per-seed delta pooled over datasets x phenotypes, median and quartiles

| leakage_type | median_delta_r | q1_delta_r | q3_delta_r | median_delta_q2 | q1_delta_q2 | q3_delta_q2 | n_rows |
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

## Fig. 8 median r_coef vs gold standard (sheet `figure_8`)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | 0.816 | 0.759 | 0.683 | 0.575 | 0.835 | 0.312 | 0.482 | 0.742 | 0.472 | 0.588 | 0.810 | 0.558 |
| No site correction | 0.751 | 0.867 | 0.891 | 0.976 | 0.959 | 0.964 | 0.990 | 0.975 | 0.963 |  |  |  |
| No site or covariate | 0.759 | 0.707 | 0.631 | 0.566 | 0.812 | 0.324 | 0.483 | 0.743 | 0.464 |  |  |  |
| Leaky feature selection | 0.722 | 0.638 | 0.582 | 0.538 | 0.688 | 0.394 | 0.548 | 0.654 | 0.476 | 0.553 | 0.691 | 0.532 |
| Leaky site correction | 0.916 | 0.966 | 0.923 | 0.993 | 0.988 | 0.967 | 0.996 | 0.986 | 0.985 |  |  |  |
| Leaky covariate regression | 0.996 | 0.982 | 0.988 | 0.993 | 0.976 | 0.965 | 0.928 | 0.896 | 0.963 | 0.995 | 0.949 | 0.925 |
| Family leakage | 0.940 | 0.904 | 0.929 |  |  |  | 0.942 | 0.790 | 0.905 |  |  |  |
| Subject leakage (5%) | 0.916 | 0.874 | 0.903 | 0.953 | 0.821 | 0.907 | 0.928 | 0.777 | 0.881 | 0.939 | 0.782 | 0.794 |
| Subject leakage (10%) | 0.898 | 0.852 | 0.883 | 0.942 | 0.799 | 0.885 | 0.916 | 0.762 | 0.863 | 0.926 | 0.760 | 0.778 |
| Subject leakage (20%) | 0.876 | 0.827 | 0.860 | 0.928 | 0.772 | 0.860 | 0.880 | 0.739 | 0.843 | 0.911 | 0.740 | 0.759 |

### Fig. 8 median r_coef vs gold standard: range across dataset x phenotype (min / max)

| leakage_type | min | max |
|---|---|---|
| No covariate regression | 0.312 | 0.835 |
| No site correction | 0.751 | 0.990 |
| No site or covariate | 0.324 | 0.812 |
| Leaky feature selection | 0.394 | 0.722 |
| Leaky site correction | 0.916 | 0.996 |
| Leaky covariate regression | 0.896 | 0.996 |
| Family leakage | 0.790 | 0.942 |
| Subject leakage (5%) | 0.777 | 0.953 |
| Subject leakage (10%) | 0.760 | 0.942 |
| Subject leakage (20%) | 0.739 | 0.928 |

## Supp. Fig. 8 median subnetwork rank correlation vs gold standard (sheet `figure_s8`)

| leakage_type | abcd/Age | abcd/Attention problems | abcd/Matrix reasoning | hbn/Age | hbn/Attention problems | hbn/Matrix reasoning | hcpd/Age | hcpd/Attention problems | hcpd/Matrix reasoning | pnc/Age | pnc/Attention problems | pnc/Matrix reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | 0.789 | 0.883 | 0.750 | 0.449 | 0.777 | 0.341 | 0.442 | 0.726 | 0.560 | 0.285 | 0.709 | 0.503 |
| No site correction | 0.868 | 0.910 | 0.943 | 0.990 | 0.965 | 0.989 | 0.993 | 0.988 | 0.973 |  |  |  |
| No site or covariate | 0.876 | 0.840 | 0.759 | 0.443 | 0.733 | 0.350 | 0.437 | 0.751 | 0.541 |  |  |  |
| Leaky feature selection | 0.850 | 0.823 | 0.745 | 0.412 | 0.629 | 0.408 | 0.428 | 0.743 | 0.463 | 0.250 | 0.573 | 0.492 |
| Leaky site correction | 0.952 | 0.984 | 0.924 | 0.997 | 0.990 | 0.991 | 0.996 | 0.991 | 0.992 |  |  |  |
| Leaky covariate regression | 0.999 | 0.993 | 0.994 | 0.997 | 0.982 | 0.991 | 0.994 | 0.978 | 0.980 | 0.998 | 0.979 | 0.993 |
| Family leakage | 0.984 | 0.963 | 0.966 |  |  |  | 0.970 | 0.854 | 0.937 |  |  |  |
| Subject leakage (5%) | 0.980 | 0.949 | 0.956 | 0.985 | 0.832 | 0.977 | 0.965 | 0.819 | 0.915 | 0.981 | 0.808 | 0.953 |
| Subject leakage (10%) | 0.977 | 0.941 | 0.950 | 0.981 | 0.806 | 0.971 | 0.961 | 0.810 | 0.905 | 0.977 | 0.774 | 0.945 |
| Subject leakage (20%) | 0.972 | 0.932 | 0.942 | 0.980 | 0.790 | 0.968 | 0.952 | 0.797 | 0.891 | 0.975 | 0.754 | 0.939 |

### Supp. Fig. 8 median subnetwork rank correlation vs gold standard: range across dataset x phenotype (min / max)

| leakage_type | min | max |
|---|---|---|
| No covariate regression | 0.285 | 0.883 |
| No site correction | 0.868 | 0.993 |
| No site or covariate | 0.350 | 0.876 |
| Leaky feature selection | 0.250 | 0.850 |
| Leaky site correction | 0.924 | 0.997 |
| Leaky covariate regression | 0.978 | 0.999 |
| Family leakage | 0.854 | 0.984 |
| Subject leakage (5%) | 0.808 | 0.985 |
| Subject leakage (10%) | 0.774 | 0.981 |
| Subject leakage (20%) | 0.754 | 0.980 |

## Supp. Fig. 7 (sheet `figure_s7`): coefficient-correlation matrices, row/column order as in the figure

### ABCD - Age (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.815 | 0.752 | 0.759 | 0.996 | 0.940 | 0.722 | 0.916 | 0.916 | 0.898 | 0.876 |
| No covariate regression | 0.815 | 1.000 | 0.590 | 0.776 | 0.815 | 0.798 | 0.738 | 0.726 | 0.778 | 0.765 | 0.748 |
| No site correction | 0.752 | 0.590 | 1.000 | 0.728 | 0.752 | 0.741 | 0.671 | 0.805 | 0.723 | 0.709 | 0.691 |
| No site or covariate | 0.759 | 0.776 | 0.728 | 1.000 | 0.759 | 0.747 | 0.872 | 0.694 | 0.729 | 0.715 | 0.698 |
| Leaky covariate regression | 0.996 | 0.815 | 0.752 | 0.759 | 1.000 | 0.940 | 0.721 | 0.916 | 0.916 | 0.898 | 0.876 |
| Family leakage | 0.940 | 0.798 | 0.741 | 0.747 | 0.940 | 1.000 | 0.722 | 0.893 | 0.922 | 0.901 | 0.878 |
| Leaky feature selection | 0.722 | 0.738 | 0.671 | 0.872 | 0.721 | 0.722 | 1.000 | 0.669 | 0.703 | 0.688 | 0.671 |
| Leaky site correction | 0.916 | 0.726 | 0.805 | 0.694 | 0.916 | 0.893 | 0.669 | 1.000 | 0.870 | 0.853 | 0.833 |
| Subject leakage (5%) | 0.916 | 0.778 | 0.723 | 0.729 | 0.916 | 0.922 | 0.703 | 0.870 | 1.000 | 0.924 | 0.891 |
| Subject leakage (10%) | 0.898 | 0.765 | 0.709 | 0.715 | 0.898 | 0.901 | 0.688 | 0.853 | 0.924 | 1.000 | 0.906 |
| Subject leakage (20%) | 0.876 | 0.748 | 0.691 | 0.698 | 0.876 | 0.878 | 0.671 | 0.833 | 0.891 | 0.906 | 1.000 |

### ABCD - Attention problems (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.760 | 0.867 | 0.707 | 0.982 | 0.904 | 0.638 | 0.966 | 0.875 | 0.851 | 0.826 |
| No covariate regression | 0.760 | 1.000 | 0.707 | 0.889 | 0.759 | 0.738 | 0.806 | 0.740 | 0.714 | 0.695 | 0.673 |
| No site correction | 0.867 | 0.707 | 1.000 | 0.756 | 0.866 | 0.827 | 0.659 | 0.858 | 0.800 | 0.780 | 0.756 |
| No site or covariate | 0.707 | 0.889 | 0.756 | 1.000 | 0.707 | 0.689 | 0.856 | 0.684 | 0.667 | 0.650 | 0.629 |
| Leaky covariate regression | 0.982 | 0.759 | 0.866 | 0.707 | 1.000 | 0.902 | 0.636 | 0.961 | 0.873 | 0.850 | 0.825 |
| Family leakage | 0.904 | 0.738 | 0.827 | 0.689 | 0.902 | 1.000 | 0.637 | 0.894 | 0.885 | 0.856 | 0.828 |
| Leaky feature selection | 0.638 | 0.806 | 0.659 | 0.856 | 0.636 | 0.637 | 1.000 | 0.614 | 0.616 | 0.600 | 0.580 |
| Leaky site correction | 0.966 | 0.740 | 0.858 | 0.684 | 0.961 | 0.894 | 0.614 | 1.000 | 0.866 | 0.843 | 0.818 |
| Subject leakage (5%) | 0.875 | 0.714 | 0.800 | 0.667 | 0.873 | 0.885 | 0.616 | 0.866 | 1.000 | 0.886 | 0.844 |
| Subject leakage (10%) | 0.851 | 0.695 | 0.780 | 0.650 | 0.850 | 0.856 | 0.600 | 0.843 | 0.886 | 1.000 | 0.865 |
| Subject leakage (20%) | 0.826 | 0.673 | 0.756 | 0.629 | 0.825 | 0.828 | 0.580 | 0.818 | 0.844 | 0.865 | 1.000 |

### ABCD - Matrix reasoning (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.683 | 0.890 | 0.631 | 0.988 | 0.929 | 0.582 | 0.923 | 0.903 | 0.883 | 0.860 |
| No covariate regression | 0.683 | 1.000 | 0.654 | 0.885 | 0.684 | 0.671 | 0.791 | 0.672 | 0.652 | 0.639 | 0.621 |
| No site correction | 0.890 | 0.654 | 1.000 | 0.668 | 0.889 | 0.866 | 0.608 | 0.826 | 0.841 | 0.822 | 0.797 |
| No site or covariate | 0.631 | 0.885 | 0.668 | 1.000 | 0.631 | 0.622 | 0.862 | 0.602 | 0.604 | 0.591 | 0.574 |
| Leaky covariate regression | 0.988 | 0.684 | 0.889 | 0.631 | 1.000 | 0.928 | 0.582 | 0.922 | 0.902 | 0.883 | 0.859 |
| Family leakage | 0.929 | 0.671 | 0.866 | 0.622 | 0.928 | 1.000 | 0.582 | 0.887 | 0.912 | 0.888 | 0.861 |
| Leaky feature selection | 0.582 | 0.791 | 0.608 | 0.862 | 0.582 | 0.582 | 1.000 | 0.553 | 0.565 | 0.552 | 0.535 |
| Leaky site correction | 0.923 | 0.672 | 0.826 | 0.602 | 0.922 | 0.887 | 0.553 | 1.000 | 0.863 | 0.845 | 0.824 |
| Subject leakage (5%) | 0.903 | 0.652 | 0.841 | 0.604 | 0.902 | 0.912 | 0.565 | 0.863 | 1.000 | 0.912 | 0.875 |
| Subject leakage (10%) | 0.883 | 0.639 | 0.822 | 0.591 | 0.883 | 0.888 | 0.552 | 0.845 | 0.912 | 1.000 | 0.891 |
| Subject leakage (20%) | 0.860 | 0.621 | 0.797 | 0.574 | 0.859 | 0.861 | 0.535 | 0.824 | 0.875 | 0.891 | 1.000 |

### HBN - Age (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.575 | 0.976 | 0.567 | 0.993 |  | 0.538 | 0.993 | 0.953 | 0.942 | 0.927 |
| No covariate regression | 0.575 | 1.000 | 0.566 | 0.975 | 0.575 |  | 0.912 | 0.562 | 0.567 | 0.561 | 0.552 |
| No site correction | 0.976 | 0.566 | 1.000 | 0.565 | 0.975 |  | 0.533 | 0.977 | 0.941 | 0.930 | 0.915 |
| No site or covariate | 0.567 | 0.975 | 0.565 | 1.000 | 0.567 |  | 0.920 | 0.554 | 0.559 | 0.553 | 0.544 |
| Leaky covariate regression | 0.993 | 0.575 | 0.975 | 0.567 | 1.000 |  | 0.538 | 0.990 | 0.952 | 0.941 | 0.927 |
| Family leakage |  |  |  |  |  |  |  |  |  |  |  |
| Leaky feature selection | 0.538 | 0.912 | 0.533 | 0.920 | 0.538 |  | 1.000 | 0.527 | 0.532 | 0.527 | 0.519 |
| Leaky site correction | 0.993 | 0.562 | 0.977 | 0.554 | 0.990 |  | 0.527 | 1.000 | 0.951 | 0.940 | 0.926 |
| Subject leakage (5%) | 0.953 | 0.567 | 0.941 | 0.559 | 0.952 |  | 0.532 | 0.951 | 1.000 | 0.956 | 0.936 |
| Subject leakage (10%) | 0.942 | 0.561 | 0.930 | 0.553 | 0.941 |  | 0.527 | 0.940 | 0.956 | 1.000 | 0.947 |
| Subject leakage (20%) | 0.927 | 0.552 | 0.915 | 0.544 | 0.927 |  | 0.519 | 0.926 | 0.936 | 0.947 | 1.000 |

### HBN - Attention problems (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.834 | 0.959 | 0.811 | 0.974 |  | 0.688 | 0.987 | 0.820 | 0.798 | 0.772 |
| No covariate regression | 0.834 | 1.000 | 0.842 | 0.959 | 0.835 |  | 0.790 | 0.835 | 0.754 | 0.736 | 0.714 |
| No site correction | 0.959 | 0.842 | 1.000 | 0.832 | 0.951 |  | 0.704 | 0.961 | 0.815 | 0.792 | 0.768 |
| No site or covariate | 0.811 | 0.959 | 0.832 | 1.000 | 0.812 |  | 0.801 | 0.812 | 0.739 | 0.722 | 0.701 |
| Leaky covariate regression | 0.974 | 0.835 | 0.951 | 0.812 | 1.000 |  | 0.686 | 0.973 | 0.819 | 0.796 | 0.771 |
| Family leakage |  |  |  |  |  |  |  |  |  |  |  |
| Leaky feature selection | 0.688 | 0.790 | 0.704 | 0.801 | 0.686 |  | 1.000 | 0.689 | 0.673 | 0.660 | 0.645 |
| Leaky site correction | 0.987 | 0.835 | 0.961 | 0.812 | 0.973 |  | 0.689 | 1.000 | 0.820 | 0.798 | 0.772 |
| Subject leakage (5%) | 0.820 | 0.754 | 0.815 | 0.739 | 0.819 |  | 0.673 | 0.820 | 1.000 | 0.833 | 0.795 |
| Subject leakage (10%) | 0.798 | 0.736 | 0.792 | 0.722 | 0.796 |  | 0.660 | 0.798 | 0.833 | 1.000 | 0.822 |
| Subject leakage (20%) | 0.772 | 0.714 | 0.768 | 0.701 | 0.771 |  | 0.645 | 0.772 | 0.795 | 0.822 | 1.000 |

### HBN - Matrix reasoning (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.313 | 0.964 | 0.325 | 0.958 |  | 0.394 | 0.967 | 0.907 | 0.884 | 0.856 |
| No covariate regression | 0.313 | 1.000 | 0.302 | 0.934 | 0.315 |  | 0.684 | 0.331 | 0.300 | 0.295 | 0.289 |
| No site correction | 0.964 | 0.302 | 1.000 | 0.322 | 0.940 |  | 0.388 | 0.932 | 0.895 | 0.872 | 0.844 |
| No site or covariate | 0.325 | 0.934 | 0.322 | 1.000 | 0.327 |  | 0.692 | 0.335 | 0.311 | 0.306 | 0.300 |
| Leaky covariate regression | 0.958 | 0.315 | 0.940 | 0.327 | 1.000 |  | 0.389 | 0.941 | 0.893 | 0.871 | 0.844 |
| Family leakage |  |  |  |  |  |  |  |  |  |  |  |
| Leaky feature selection | 0.394 | 0.684 | 0.388 | 0.692 | 0.389 |  | 1.000 | 0.405 | 0.383 | 0.376 | 0.365 |
| Leaky site correction | 0.967 | 0.331 | 0.932 | 0.335 | 0.941 |  | 0.405 | 1.000 | 0.893 | 0.871 | 0.844 |
| Subject leakage (5%) | 0.907 | 0.300 | 0.895 | 0.311 | 0.893 |  | 0.383 | 0.893 | 1.000 | 0.862 | 0.834 |
| Subject leakage (10%) | 0.884 | 0.295 | 0.872 | 0.306 | 0.871 |  | 0.376 | 0.871 | 0.862 | 1.000 | 0.892 |
| Subject leakage (20%) | 0.856 | 0.289 | 0.844 | 0.300 | 0.844 |  | 0.365 | 0.844 | 0.834 | 0.892 | 1.000 |

### HCPD - Age (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.488 | 0.983 | 0.488 | 0.932 | 0.953 | 0.551 | 0.989 | 0.932 | 0.914 | 0.878 |
| No covariate regression | 0.488 | 1.000 | 0.494 | 0.982 | 0.516 | 0.485 | 0.839 | 0.492 | 0.491 | 0.497 | 0.502 |
| No site correction | 0.983 | 0.494 | 1.000 | 0.498 | 0.934 | 0.945 | 0.553 | 0.987 | 0.927 | 0.911 | 0.879 |
| No site or covariate | 0.488 | 0.982 | 0.498 | 1.000 | 0.516 | 0.485 | 0.838 | 0.491 | 0.491 | 0.496 | 0.501 |
| Leaky covariate regression | 0.932 | 0.516 | 0.934 | 0.516 | 1.000 | 0.903 | 0.526 | 0.938 | 0.901 | 0.898 | 0.893 |
| Family leakage | 0.953 | 0.485 | 0.945 | 0.485 | 0.903 | 1.000 | 0.546 | 0.948 | 0.941 | 0.917 | 0.881 |
| Leaky feature selection | 0.551 | 0.839 | 0.553 | 0.838 | 0.526 | 0.546 | 1.000 | 0.549 | 0.538 | 0.531 | 0.512 |
| Leaky site correction | 0.989 | 0.492 | 0.987 | 0.491 | 0.938 | 0.948 | 0.549 | 1.000 | 0.930 | 0.914 | 0.881 |
| Subject leakage (5%) | 0.932 | 0.491 | 0.927 | 0.491 | 0.901 | 0.941 | 0.538 | 0.930 | 1.000 | 0.934 | 0.896 |
| Subject leakage (10%) | 0.914 | 0.497 | 0.911 | 0.496 | 0.898 | 0.917 | 0.531 | 0.914 | 0.934 | 1.000 | 0.914 |
| Subject leakage (20%) | 0.878 | 0.502 | 0.879 | 0.501 | 0.893 | 0.881 | 0.512 | 0.881 | 0.896 | 0.914 | 1.000 |

### HCPD - Attention problems (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.742 | 0.963 | 0.743 | 0.897 | 0.797 | 0.660 | 0.976 | 0.784 | 0.764 | 0.742 |
| No covariate regression | 0.742 | 1.000 | 0.740 | 0.975 | 0.757 | 0.689 | 0.766 | 0.748 | 0.682 | 0.668 | 0.655 |
| No site correction | 0.963 | 0.740 | 1.000 | 0.745 | 0.886 | 0.802 | 0.668 | 0.968 | 0.790 | 0.768 | 0.747 |
| No site or covariate | 0.743 | 0.975 | 0.745 | 1.000 | 0.758 | 0.689 | 0.766 | 0.749 | 0.682 | 0.668 | 0.655 |
| Leaky covariate regression | 0.897 | 0.757 | 0.886 | 0.758 | 1.000 | 0.776 | 0.621 | 0.891 | 0.759 | 0.745 | 0.730 |
| Family leakage | 0.797 | 0.689 | 0.802 | 0.689 | 0.776 | 1.000 | 0.650 | 0.800 | 0.805 | 0.783 | 0.750 |
| Leaky feature selection | 0.660 | 0.766 | 0.668 | 0.766 | 0.621 | 0.650 | 1.000 | 0.671 | 0.647 | 0.628 | 0.612 |
| Leaky site correction | 0.976 | 0.748 | 0.968 | 0.749 | 0.891 | 0.800 | 0.671 | 1.000 | 0.789 | 0.768 | 0.746 |
| Subject leakage (5%) | 0.784 | 0.682 | 0.790 | 0.682 | 0.759 | 0.805 | 0.647 | 0.789 | 1.000 | 0.815 | 0.769 |
| Subject leakage (10%) | 0.764 | 0.668 | 0.768 | 0.668 | 0.745 | 0.783 | 0.628 | 0.768 | 0.815 | 1.000 | 0.783 |
| Subject leakage (20%) | 0.742 | 0.655 | 0.747 | 0.655 | 0.730 | 0.750 | 0.612 | 0.746 | 0.769 | 0.783 | 1.000 |

### HCPD - Matrix reasoning (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.474 | 0.963 | 0.464 | 0.962 | 0.905 | 0.476 | 0.985 | 0.881 | 0.864 | 0.842 |
| No covariate regression | 0.474 | 1.000 | 0.479 | 0.941 | 0.473 | 0.462 | 0.767 | 0.474 | 0.454 | 0.446 | 0.435 |
| No site correction | 0.963 | 0.479 | 1.000 | 0.473 | 0.945 | 0.894 | 0.479 | 0.962 | 0.870 | 0.852 | 0.830 |
| No site or covariate | 0.464 | 0.941 | 0.473 | 1.000 | 0.462 | 0.451 | 0.771 | 0.463 | 0.443 | 0.436 | 0.426 |
| Leaky covariate regression | 0.962 | 0.473 | 0.945 | 0.462 | 1.000 | 0.897 | 0.469 | 0.958 | 0.874 | 0.857 | 0.835 |
| Family leakage | 0.905 | 0.462 | 0.894 | 0.451 | 0.897 | 1.000 | 0.476 | 0.902 | 0.897 | 0.876 | 0.852 |
| Leaky feature selection | 0.476 | 0.767 | 0.479 | 0.771 | 0.469 | 0.476 | 1.000 | 0.473 | 0.466 | 0.457 | 0.445 |
| Leaky site correction | 0.985 | 0.474 | 0.962 | 0.463 | 0.958 | 0.902 | 0.473 | 1.000 | 0.878 | 0.861 | 0.840 |
| Subject leakage (5%) | 0.881 | 0.454 | 0.870 | 0.443 | 0.874 | 0.897 | 0.466 | 0.878 | 1.000 | 0.903 | 0.869 |
| Subject leakage (10%) | 0.864 | 0.446 | 0.852 | 0.436 | 0.857 | 0.876 | 0.457 | 0.861 | 0.903 | 1.000 | 0.890 |
| Subject leakage (20%) | 0.842 | 0.435 | 0.830 | 0.426 | 0.835 | 0.852 | 0.445 | 0.840 | 0.869 | 0.890 | 1.000 |

### PNC - Age (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.588 |  |  | 0.995 |  | 0.553 |  | 0.939 | 0.926 | 0.911 |
| No covariate regression | 0.588 | 1.000 |  |  | 0.588 |  | 0.917 |  | 0.578 | 0.573 | 0.566 |
| No site correction |  |  |  |  |  |  |  |  |  |  |  |
| No site or covariate |  |  |  |  |  |  |  |  |  |  |  |
| Leaky covariate regression | 0.995 | 0.588 |  |  | 1.000 |  | 0.553 |  | 0.939 | 0.926 | 0.911 |
| Family leakage |  |  |  |  |  |  |  |  |  |  |  |
| Leaky feature selection | 0.553 | 0.917 |  |  | 0.553 |  | 1.000 |  | 0.547 | 0.542 | 0.536 |
| Leaky site correction |  |  |  |  |  |  |  |  |  |  |  |
| Subject leakage (5%) | 0.939 | 0.578 |  |  | 0.939 |  | 0.547 |  | 1.000 | 0.942 | 0.921 |
| Subject leakage (10%) | 0.926 | 0.573 |  |  | 0.926 |  | 0.542 |  | 0.942 | 1.000 | 0.934 |
| Subject leakage (20%) | 0.911 | 0.566 |  |  | 0.911 |  | 0.536 |  | 0.921 | 0.934 | 1.000 |

### PNC - Attention problems (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.807 |  |  | 0.948 |  | 0.691 |  | 0.780 | 0.759 | 0.740 |
| No covariate regression | 0.807 | 1.000 |  |  | 0.820 |  | 0.793 |  | 0.729 | 0.713 | 0.696 |
| No site correction |  |  |  |  |  |  |  |  |  |  |  |
| No site or covariate |  |  |  |  |  |  |  |  |  |  |  |
| Leaky covariate regression | 0.948 | 0.820 |  |  | 1.000 |  | 0.692 |  | 0.789 | 0.770 | 0.751 |
| Family leakage |  |  |  |  |  |  |  |  |  |  |  |
| Leaky feature selection | 0.691 | 0.793 |  |  | 0.692 |  | 1.000 |  | 0.674 | 0.663 | 0.648 |
| Leaky site correction |  |  |  |  |  |  |  |  |  |  |  |
| Subject leakage (5%) | 0.780 | 0.729 |  |  | 0.789 |  | 0.674 |  | 1.000 | 0.803 | 0.771 |
| Subject leakage (10%) | 0.759 | 0.713 |  |  | 0.770 |  | 0.663 |  | 0.803 | 1.000 | 0.801 |
| Subject leakage (20%) | 0.740 | 0.696 |  |  | 0.751 |  | 0.648 |  | 0.771 | 0.801 | 1.000 |

### PNC - Matrix reasoning (matrix size 11x11; c1..c11 follow the row order; NaN = pipeline unavailable)

| index | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gold standard | 1.000 | 0.558 |  |  | 0.920 |  | 0.539 |  | 0.794 | 0.777 | 0.758 |
| No covariate regression | 0.558 | 1.000 |  |  | 0.564 |  | 0.754 |  | 0.535 | 0.527 | 0.517 |
| No site correction |  |  |  |  |  |  |  |  |  |  |  |
| No site or covariate |  |  |  |  |  |  |  |  |  |  |  |
| Leaky covariate regression | 0.920 | 0.564 |  |  | 1.000 |  | 0.507 |  | 0.810 | 0.802 | 0.789 |
| Family leakage |  |  |  |  |  |  |  |  |  |  |  |
| Leaky feature selection | 0.539 | 0.754 |  |  | 0.507 |  | 1.000 |  | 0.508 | 0.487 | 0.467 |
| Leaky site correction |  |  |  |  |  |  |  |  |  |  |  |
| Subject leakage (5%) | 0.794 | 0.535 |  |  | 0.810 |  | 0.508 |  | 1.000 | 0.828 | 0.803 |
| Subject leakage (10%) | 0.777 | 0.527 |  |  | 0.802 |  | 0.487 |  | 0.828 | 1.000 | 0.845 |
| Subject leakage (20%) | 0.758 | 0.517 |  |  | 0.789 |  | 0.467 |  | 0.803 | 0.845 | 1.000 |

## Fig. 9 (sheet `figure_9`): per-evaluation delta r = r_leaky - r_gold (single 5-fold run), 10 resamples x 10 CV seeds

| dataset | pheno | leakage_type | sample_size | median | min | max | n |
|---|---|---|---|---|---|---|---|
| abcd | Age | Family leakage | 100 | -0.018 | -0.239 | 0.283 | 100 |
| abcd | Age | Family leakage | 200 | -0.010 | -0.205 | 0.137 | 100 |
| abcd | Age | Family leakage | 300 | -0.017 | -0.111 | 0.138 | 100 |
| abcd | Age | Family leakage | 400 | -0.006 | -0.114 | 0.112 | 100 |
| abcd | Age | Leaky covariate regression | 100 | -0.008 | -0.159 | 0.088 | 100 |
| abcd | Age | Leaky covariate regression | 200 | 0.000 | -0.129 | 0.061 | 100 |
| abcd | Age | Leaky covariate regression | 300 | -0.003 | -0.063 | 0.042 | 100 |
| abcd | Age | Leaky covariate regression | 400 | -0.005 | -0.078 | 0.025 | 100 |
| abcd | Age | Leaky feature selection | 100 | 0.796 | 0.503 | 1.204 | 100 |
| abcd | Age | Leaky feature selection | 200 | 0.681 | 0.551 | 1.050 | 100 |
| abcd | Age | Leaky feature selection | 300 | 0.629 | 0.440 | 0.871 | 100 |
| abcd | Age | Leaky feature selection | 400 | 0.569 | 0.411 | 0.760 | 100 |
| abcd | Age | Leaky site correction | 100 | -0.003 | -0.123 | 0.078 | 100 |
| abcd | Age | Leaky site correction | 200 | -0.008 | -0.135 | 0.077 | 100 |
| abcd | Age | Leaky site correction | 300 | -0.009 | -0.066 | 0.020 | 100 |
| abcd | Age | Leaky site correction | 400 | -0.007 | -0.058 | 0.024 | 100 |
| abcd | Age | Subject leakage (20%) | 100 | 0.356 | 0.088 | 0.708 | 100 |
| abcd | Age | Subject leakage (20%) | 200 | 0.338 | 0.124 | 0.540 | 100 |
| abcd | Age | Subject leakage (20%) | 300 | 0.311 | 0.174 | 0.513 | 100 |
| abcd | Age | Subject leakage (20%) | 400 | 0.288 | 0.113 | 0.412 | 100 |
| abcd | Attention problems | Family leakage | 100 | -0.001 | -0.229 | 0.278 | 100 |
| abcd | Attention problems | Family leakage | 200 | -0.004 | -0.179 | 0.179 | 100 |
| abcd | Attention problems | Family leakage | 300 | -0.003 | -0.123 | 0.186 | 100 |
| abcd | Attention problems | Family leakage | 400 | 0.010 | -0.102 | 0.104 | 100 |
| abcd | Attention problems | Leaky covariate regression | 100 | -0.020 | -0.165 | 0.155 | 100 |
| abcd | Attention problems | Leaky covariate regression | 200 | -0.028 | -0.183 | 0.071 | 100 |
| abcd | Attention problems | Leaky covariate regression | 300 | -0.037 | -0.184 | 0.031 | 100 |
| abcd | Attention problems | Leaky covariate regression | 400 | -0.030 | -0.135 | 0.006 | 100 |
| abcd | Attention problems | Leaky feature selection | 100 | 0.752 | 0.423 | 1.197 | 100 |
| abcd | Attention problems | Leaky feature selection | 200 | 0.614 | 0.425 | 0.956 | 100 |
| abcd | Attention problems | Leaky feature selection | 300 | 0.574 | 0.413 | 0.851 | 100 |
| abcd | Attention problems | Leaky feature selection | 400 | 0.529 | 0.361 | 0.677 | 100 |
| abcd | Attention problems | Leaky site correction | 100 | -0.003 | -0.114 | 0.152 | 100 |
| abcd | Attention problems | Leaky site correction | 200 | -0.001 | -0.068 | 0.060 | 100 |
| abcd | Attention problems | Leaky site correction | 300 | -0.007 | -0.058 | 0.030 | 100 |
| abcd | Attention problems | Leaky site correction | 400 | -0.010 | -0.045 | 0.031 | 100 |
| abcd | Attention problems | Subject leakage (20%) | 100 | 0.335 | -0.003 | 0.740 | 100 |
| abcd | Attention problems | Subject leakage (20%) | 200 | 0.271 | 0.060 | 0.504 | 100 |
| abcd | Attention problems | Subject leakage (20%) | 300 | 0.299 | 0.116 | 0.476 | 100 |
| abcd | Attention problems | Subject leakage (20%) | 400 | 0.293 | 0.111 | 0.438 | 100 |
| abcd | Matrix reasoning | Family leakage | 100 | -0.000 | -0.350 | 0.250 | 100 |
| abcd | Matrix reasoning | Family leakage | 200 | -0.007 | -0.160 | 0.151 | 100 |
| abcd | Matrix reasoning | Family leakage | 300 | 0.003 | -0.150 | 0.142 | 100 |
| abcd | Matrix reasoning | Family leakage | 400 | 0.001 | -0.118 | 0.129 | 100 |
| abcd | Matrix reasoning | Leaky covariate regression | 100 | -0.049 | -0.183 | 0.123 | 100 |
| abcd | Matrix reasoning | Leaky covariate regression | 200 | -0.044 | -0.124 | 0.039 | 100 |
| abcd | Matrix reasoning | Leaky covariate regression | 300 | -0.043 | -0.134 | 0.040 | 100 |
| abcd | Matrix reasoning | Leaky covariate regression | 400 | -0.053 | -0.105 | 0.009 | 100 |
| abcd | Matrix reasoning | Leaky feature selection | 100 | 0.774 | 0.525 | 1.170 | 100 |
| abcd | Matrix reasoning | Leaky feature selection | 200 | 0.729 | 0.370 | 0.869 | 100 |
| abcd | Matrix reasoning | Leaky feature selection | 300 | 0.622 | 0.156 | 0.755 | 100 |
| abcd | Matrix reasoning | Leaky feature selection | 400 | 0.577 | 0.094 | 0.709 | 100 |
| abcd | Matrix reasoning | Leaky site correction | 100 | -0.024 | -0.132 | 0.062 | 100 |
| abcd | Matrix reasoning | Leaky site correction | 200 | -0.030 | -0.100 | 0.025 | 100 |
| abcd | Matrix reasoning | Leaky site correction | 300 | -0.025 | -0.107 | 0.010 | 100 |
| abcd | Matrix reasoning | Leaky site correction | 400 | -0.030 | -0.108 | 0.027 | 100 |
| abcd | Matrix reasoning | Subject leakage (20%) | 100 | 0.352 | -0.028 | 0.675 | 100 |
| abcd | Matrix reasoning | Subject leakage (20%) | 200 | 0.315 | 0.110 | 0.538 | 100 |
| abcd | Matrix reasoning | Subject leakage (20%) | 300 | 0.308 | 0.132 | 0.496 | 100 |
| abcd | Matrix reasoning | Subject leakage (20%) | 400 | 0.293 | 0.170 | 0.428 | 100 |
| hbn | Age | Leaky covariate regression | 100 | -0.043 | -0.119 | 0.063 | 100 |
| hbn | Age | Leaky covariate regression | 200 | -0.022 | -0.103 | 0.021 | 100 |
| hbn | Age | Leaky covariate regression | 300 | -0.017 | -0.060 | 0.003 | 100 |
| hbn | Age | Leaky covariate regression | 400 | -0.023 | -0.055 | 0.004 | 100 |
| hbn | Age | Leaky feature selection | 100 | 0.254 | 0.049 | 0.453 | 100 |
| hbn | Age | Leaky feature selection | 200 | 0.130 | 0.061 | 0.209 | 100 |
| hbn | Age | Leaky feature selection | 300 | 0.094 | 0.039 | 0.131 | 100 |
| hbn | Age | Leaky feature selection | 400 | 0.067 | 0.002 | 0.109 | 100 |
| hbn | Age | Leaky site correction | 100 | -0.007 | -0.099 | 0.053 | 100 |
| hbn | Age | Leaky site correction | 200 | -0.003 | -0.025 | 0.014 | 100 |
| hbn | Age | Leaky site correction | 300 | -0.000 | -0.023 | 0.010 | 100 |
| hbn | Age | Leaky site correction | 400 | 0.000 | -0.017 | 0.008 | 100 |
| hbn | Age | Subject leakage (20%) | 100 | 0.118 | -0.024 | 0.352 | 100 |
| hbn | Age | Subject leakage (20%) | 200 | 0.088 | 0.029 | 0.190 | 100 |
| hbn | Age | Subject leakage (20%) | 300 | 0.077 | 0.023 | 0.121 | 100 |
| hbn | Age | Subject leakage (20%) | 400 | 0.069 | 0.024 | 0.133 | 100 |
| hbn | Attention problems | Leaky covariate regression | 100 | 0.001 | -0.190 | 0.157 | 100 |
| hbn | Attention problems | Leaky covariate regression | 200 | -0.018 | -0.103 | 0.050 | 100 |
| hbn | Attention problems | Leaky covariate regression | 300 | -0.024 | -0.133 | 0.035 | 100 |
| hbn | Attention problems | Leaky covariate regression | 400 | -0.020 | -0.076 | 0.041 | 100 |
| hbn | Attention problems | Leaky feature selection | 100 | 0.836 | 0.561 | 1.104 | 100 |
| hbn | Attention problems | Leaky feature selection | 200 | 0.758 | 0.506 | 0.915 | 100 |
| hbn | Attention problems | Leaky feature selection | 300 | 0.683 | 0.553 | 0.927 | 100 |
| hbn | Attention problems | Leaky feature selection | 400 | 0.690 | 0.438 | 0.895 | 100 |
| hbn | Attention problems | Leaky site correction | 100 | 0.010 | -0.084 | 0.071 | 100 |
| hbn | Attention problems | Leaky site correction | 200 | 0.001 | -0.037 | 0.043 | 100 |
| hbn | Attention problems | Leaky site correction | 300 | 0.002 | -0.022 | 0.022 | 100 |
| hbn | Attention problems | Leaky site correction | 400 | 0.001 | -0.025 | 0.027 | 100 |
| hbn | Attention problems | Subject leakage (20%) | 100 | 0.399 | 0.149 | 0.761 | 100 |
| hbn | Attention problems | Subject leakage (20%) | 200 | 0.379 | 0.207 | 0.558 | 100 |
| hbn | Attention problems | Subject leakage (20%) | 300 | 0.360 | 0.175 | 0.508 | 100 |
| hbn | Attention problems | Subject leakage (20%) | 400 | 0.345 | 0.192 | 0.461 | 100 |
| hbn | Matrix reasoning | Leaky covariate regression | 100 | -0.192 | -0.367 | 0.131 | 100 |
| hbn | Matrix reasoning | Leaky covariate regression | 200 | -0.181 | -0.321 | -0.087 | 100 |
| hbn | Matrix reasoning | Leaky covariate regression | 300 | -0.196 | -0.324 | -0.089 | 100 |
| hbn | Matrix reasoning | Leaky covariate regression | 400 | -0.173 | -0.256 | -0.081 | 100 |
| hbn | Matrix reasoning | Leaky feature selection | 100 | 0.612 | 0.301 | 0.886 | 100 |
| hbn | Matrix reasoning | Leaky feature selection | 200 | 0.398 | 0.233 | 0.597 | 100 |
| hbn | Matrix reasoning | Leaky feature selection | 300 | 0.300 | 0.183 | 0.459 | 100 |
| hbn | Matrix reasoning | Leaky feature selection | 400 | 0.250 | 0.177 | 0.343 | 100 |
| hbn | Matrix reasoning | Leaky site correction | 100 | -0.007 | -0.114 | 0.071 | 100 |
| hbn | Matrix reasoning | Leaky site correction | 200 | -0.001 | -0.031 | 0.019 | 100 |
| hbn | Matrix reasoning | Leaky site correction | 300 | -0.003 | -0.049 | 0.011 | 100 |
| hbn | Matrix reasoning | Leaky site correction | 400 | -0.006 | -0.020 | 0.010 | 100 |
| hbn | Matrix reasoning | Subject leakage (20%) | 100 | 0.283 | 0.035 | 0.597 | 100 |
| hbn | Matrix reasoning | Subject leakage (20%) | 200 | 0.180 | 0.044 | 0.410 | 100 |
| hbn | Matrix reasoning | Subject leakage (20%) | 300 | 0.152 | 0.076 | 0.274 | 100 |
| hbn | Matrix reasoning | Subject leakage (20%) | 400 | 0.124 | 0.050 | 0.268 | 100 |
| hcpd | Age | Family leakage | 100 | 0.005 | -0.098 | 0.074 | 100 |
| hcpd | Age | Family leakage | 200 | 0.001 | -0.059 | 0.047 | 100 |
| hcpd | Age | Family leakage | 300 | 0.001 | -0.031 | 0.040 | 100 |
| hcpd | Age | Family leakage | 400 | 0.000 | -0.024 | 0.023 | 100 |
| hcpd | Age | Leaky covariate regression | 100 | -0.028 | -0.186 | 0.052 | 100 |
| hcpd | Age | Leaky covariate regression | 200 | -0.031 | -0.083 | 0.004 | 100 |
| hcpd | Age | Leaky covariate regression | 300 | -0.028 | -0.062 | -0.000 | 100 |
| hcpd | Age | Leaky covariate regression | 400 | -0.025 | -0.051 | -0.004 | 100 |
| hcpd | Age | Leaky feature selection | 100 | 0.145 | 0.049 | 0.276 | 100 |
| hcpd | Age | Leaky feature selection | 200 | 0.072 | 0.035 | 0.118 | 100 |
| hcpd | Age | Leaky feature selection | 300 | 0.052 | 0.011 | 0.083 | 100 |
| hcpd | Age | Leaky feature selection | 400 | 0.040 | 0.018 | 0.060 | 100 |
| hcpd | Age | Leaky site correction | 100 | -0.009 | -0.065 | 0.032 | 100 |
| hcpd | Age | Leaky site correction | 200 | -0.001 | -0.038 | 0.025 | 100 |
| hcpd | Age | Leaky site correction | 300 | 0.000 | -0.006 | 0.027 | 100 |
| hcpd | Age | Leaky site correction | 400 | 0.000 | -0.018 | 0.024 | 100 |
| hcpd | Age | Subject leakage (20%) | 100 | 0.073 | -0.054 | 0.204 | 100 |
| hcpd | Age | Subject leakage (20%) | 200 | 0.058 | 0.003 | 0.138 | 100 |
| hcpd | Age | Subject leakage (20%) | 300 | 0.047 | 0.001 | 0.127 | 100 |
| hcpd | Age | Subject leakage (20%) | 400 | 0.044 | 0.005 | 0.090 | 100 |
| hcpd | Attention problems | Family leakage | 100 | 0.001 | -0.310 | 0.245 | 100 |
| hcpd | Attention problems | Family leakage | 200 | 0.013 | -0.154 | 0.118 | 100 |
| hcpd | Attention problems | Family leakage | 300 | 0.003 | -0.109 | 0.157 | 100 |
| hcpd | Attention problems | Family leakage | 400 | 0.009 | -0.132 | 0.144 | 100 |
| hcpd | Attention problems | Leaky covariate regression | 100 | -0.036 | -0.206 | 0.091 | 100 |
| hcpd | Attention problems | Leaky covariate regression | 200 | -0.064 | -0.186 | 0.054 | 100 |
| hcpd | Attention problems | Leaky covariate regression | 300 | -0.068 | -0.170 | 0.025 | 100 |
| hcpd | Attention problems | Leaky covariate regression | 400 | -0.064 | -0.142 | -0.006 | 100 |
| hcpd | Attention problems | Leaky feature selection | 100 | 0.746 | 0.400 | 1.087 | 100 |
| hcpd | Attention problems | Leaky feature selection | 200 | 0.652 | 0.398 | 0.883 | 100 |
| hcpd | Attention problems | Leaky feature selection | 300 | 0.558 | 0.383 | 0.714 | 100 |
| hcpd | Attention problems | Leaky feature selection | 400 | 0.499 | 0.393 | 0.645 | 100 |
| hcpd | Attention problems | Leaky site correction | 100 | 0.002 | -0.146 | 0.085 | 100 |
| hcpd | Attention problems | Leaky site correction | 200 | 0.002 | -0.067 | 0.045 | 100 |
| hcpd | Attention problems | Leaky site correction | 300 | 0.001 | -0.027 | 0.030 | 100 |
| hcpd | Attention problems | Leaky site correction | 400 | 0.002 | -0.014 | 0.033 | 100 |
| hcpd | Attention problems | Subject leakage (20%) | 100 | 0.332 | -0.079 | 0.730 | 100 |
| hcpd | Attention problems | Subject leakage (20%) | 200 | 0.307 | 0.028 | 0.633 | 100 |
| hcpd | Attention problems | Subject leakage (20%) | 300 | 0.300 | 0.090 | 0.483 | 100 |
| hcpd | Attention problems | Subject leakage (20%) | 400 | 0.294 | 0.139 | 0.502 | 100 |
| hcpd | Matrix reasoning | Family leakage | 100 | 0.014 | -0.184 | 0.313 | 100 |
| hcpd | Matrix reasoning | Family leakage | 200 | 0.011 | -0.180 | 0.126 | 100 |
| hcpd | Matrix reasoning | Family leakage | 300 | 0.010 | -0.092 | 0.111 | 100 |
| hcpd | Matrix reasoning | Family leakage | 400 | 0.008 | -0.064 | 0.058 | 100 |
| hcpd | Matrix reasoning | Leaky covariate regression | 100 | -0.150 | -0.437 | 0.043 | 100 |
| hcpd | Matrix reasoning | Leaky covariate regression | 200 | -0.135 | -0.254 | -0.062 | 100 |
| hcpd | Matrix reasoning | Leaky covariate regression | 300 | -0.112 | -0.240 | -0.044 | 100 |
| hcpd | Matrix reasoning | Leaky covariate regression | 400 | -0.096 | -0.205 | -0.071 | 100 |
| hcpd | Matrix reasoning | Leaky feature selection | 100 | 0.364 | 0.130 | 0.906 | 100 |
| hcpd | Matrix reasoning | Leaky feature selection | 200 | 0.290 | 0.102 | 0.436 | 100 |
| hcpd | Matrix reasoning | Leaky feature selection | 300 | 0.204 | 0.138 | 0.283 | 100 |
| hcpd | Matrix reasoning | Leaky feature selection | 400 | 0.181 | 0.131 | 0.230 | 100 |
| hcpd | Matrix reasoning | Leaky site correction | 100 | -0.004 | -0.069 | 0.125 | 100 |
| hcpd | Matrix reasoning | Leaky site correction | 200 | -0.012 | -0.046 | 0.042 | 100 |
| hcpd | Matrix reasoning | Leaky site correction | 300 | -0.012 | -0.032 | 0.005 | 100 |
| hcpd | Matrix reasoning | Leaky site correction | 400 | -0.012 | -0.023 | -0.001 | 100 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 100 | 0.242 | -0.057 | 0.650 | 100 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 200 | 0.186 | 0.037 | 0.324 | 100 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 300 | 0.165 | 0.088 | 0.280 | 100 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 400 | 0.151 | 0.084 | 0.229 | 100 |
| pnc | Age | Leaky covariate regression | 100 | -0.037 | -0.177 | 0.110 | 100 |
| pnc | Age | Leaky covariate regression | 200 | -0.025 | -0.132 | 0.021 | 100 |
| pnc | Age | Leaky covariate regression | 300 | -0.009 | -0.078 | 0.026 | 100 |
| pnc | Age | Leaky covariate regression | 400 | -0.008 | -0.042 | 0.021 | 100 |
| pnc | Age | Leaky feature selection | 100 | 0.421 | 0.272 | 0.698 | 100 |
| pnc | Age | Leaky feature selection | 200 | 0.287 | 0.213 | 0.446 | 100 |
| pnc | Age | Leaky feature selection | 300 | 0.231 | 0.176 | 0.301 | 100 |
| pnc | Age | Leaky feature selection | 400 | 0.193 | 0.129 | 0.269 | 100 |
| pnc | Age | Subject leakage (20%) | 100 | 0.186 | -0.020 | 0.369 | 100 |
| pnc | Age | Subject leakage (20%) | 200 | 0.148 | 0.063 | 0.285 | 100 |
| pnc | Age | Subject leakage (20%) | 300 | 0.138 | 0.080 | 0.203 | 100 |
| pnc | Age | Subject leakage (20%) | 400 | 0.115 | 0.048 | 0.176 | 100 |
| pnc | Attention problems | Leaky covariate regression | 100 | -0.035 | -0.333 | 0.106 | 100 |
| pnc | Attention problems | Leaky covariate regression | 200 | -0.049 | -0.142 | 0.051 | 100 |
| pnc | Attention problems | Leaky covariate regression | 300 | -0.053 | -0.111 | 0.027 | 100 |
| pnc | Attention problems | Leaky covariate regression | 400 | -0.030 | -0.145 | 0.028 | 100 |
| pnc | Attention problems | Leaky feature selection | 100 | 0.787 | 0.425 | 1.070 | 100 |
| pnc | Attention problems | Leaky feature selection | 200 | 0.737 | 0.476 | 0.960 | 100 |
| pnc | Attention problems | Leaky feature selection | 300 | 0.673 | 0.479 | 0.928 | 100 |
| pnc | Attention problems | Leaky feature selection | 400 | 0.642 | 0.436 | 0.796 | 100 |
| pnc | Attention problems | Subject leakage (20%) | 100 | 0.344 | 0.074 | 0.688 | 100 |
| pnc | Attention problems | Subject leakage (20%) | 200 | 0.346 | 0.125 | 0.640 | 100 |
| pnc | Attention problems | Subject leakage (20%) | 300 | 0.346 | 0.128 | 0.513 | 100 |
| pnc | Attention problems | Subject leakage (20%) | 400 | 0.326 | 0.182 | 0.517 | 100 |
| pnc | Matrix reasoning | Leaky covariate regression | 100 | -0.076 | -0.247 | 0.068 | 100 |
| pnc | Matrix reasoning | Leaky covariate regression | 200 | -0.047 | -0.164 | 0.023 | 100 |
| pnc | Matrix reasoning | Leaky covariate regression | 300 | -0.040 | -0.129 | 0.003 | 100 |
| pnc | Matrix reasoning | Leaky covariate regression | 400 | -0.061 | -0.190 | -0.014 | 100 |
| pnc | Matrix reasoning | Leaky feature selection | 100 | 0.650 | 0.441 | 0.950 | 100 |
| pnc | Matrix reasoning | Leaky feature selection | 200 | 0.554 | 0.339 | 0.750 | 100 |
| pnc | Matrix reasoning | Leaky feature selection | 300 | 0.480 | 0.298 | 0.604 | 100 |
| pnc | Matrix reasoning | Leaky feature selection | 400 | 0.409 | 0.228 | 0.615 | 100 |
| pnc | Matrix reasoning | Subject leakage (20%) | 100 | 0.303 | 0.028 | 0.558 | 100 |
| pnc | Matrix reasoning | Subject leakage (20%) | 200 | 0.260 | 0.136 | 0.497 | 100 |
| pnc | Matrix reasoning | Subject leakage (20%) | 300 | 0.237 | 0.093 | 0.358 | 100 |
| pnc | Matrix reasoning | Subject leakage (20%) | 400 | 0.242 | 0.063 | 0.392 | 100 |

## Supp. Fig. 9 (sheet `figure_s9`): delta r of medians over 10 CV seeds, per resample

| dataset | pheno | leakage_type | sample_size | median | min | max | n |
|---|---|---|---|---|---|---|---|
| abcd | Age | Family leakage | 100 | -0.009 | -0.075 | 0.024 | 10 |
| abcd | Age | Family leakage | 200 | -0.017 | -0.050 | 0.043 | 10 |
| abcd | Age | Family leakage | 300 | -0.009 | -0.049 | 0.006 | 10 |
| abcd | Age | Family leakage | 400 | -0.001 | -0.026 | 0.020 | 10 |
| abcd | Age | Leaky covariate regression | 100 | -0.020 | -0.107 | 0.035 | 10 |
| abcd | Age | Leaky covariate regression | 200 | -0.000 | -0.100 | 0.023 | 10 |
| abcd | Age | Leaky covariate regression | 300 | 0.001 | -0.056 | 0.008 | 10 |
| abcd | Age | Leaky covariate regression | 400 | -0.005 | -0.067 | 0.007 | 10 |
| abcd | Age | Leaky feature selection | 100 | 0.797 | 0.562 | 1.122 | 10 |
| abcd | Age | Leaky feature selection | 200 | 0.655 | 0.569 | 0.957 | 10 |
| abcd | Age | Leaky feature selection | 300 | 0.623 | 0.502 | 0.850 | 10 |
| abcd | Age | Leaky feature selection | 400 | 0.566 | 0.450 | 0.712 | 10 |
| abcd | Age | Leaky site correction | 100 | 0.001 | -0.092 | 0.022 | 10 |
| abcd | Age | Leaky site correction | 200 | -0.011 | -0.051 | 0.024 | 10 |
| abcd | Age | Leaky site correction | 300 | -0.008 | -0.051 | 0.013 | 10 |
| abcd | Age | Leaky site correction | 400 | -0.005 | -0.050 | 0.007 | 10 |
| abcd | Age | Subject leakage (20%) | 100 | 0.370 | 0.216 | 0.554 | 10 |
| abcd | Age | Subject leakage (20%) | 200 | 0.300 | 0.261 | 0.466 | 10 |
| abcd | Age | Subject leakage (20%) | 300 | 0.293 | 0.246 | 0.409 | 10 |
| abcd | Age | Subject leakage (20%) | 400 | 0.279 | 0.243 | 0.360 | 10 |
| abcd | Attention problems | Family leakage | 100 | 0.016 | -0.070 | 0.053 | 10 |
| abcd | Attention problems | Family leakage | 200 | 0.012 | -0.039 | 0.032 | 10 |
| abcd | Attention problems | Family leakage | 300 | 0.009 | -0.046 | 0.040 | 10 |
| abcd | Attention problems | Family leakage | 400 | 0.004 | -0.013 | 0.022 | 10 |
| abcd | Attention problems | Leaky covariate regression | 100 | -0.027 | -0.147 | 0.060 | 10 |
| abcd | Attention problems | Leaky covariate regression | 200 | -0.041 | -0.157 | 0.028 | 10 |
| abcd | Attention problems | Leaky covariate regression | 300 | -0.038 | -0.142 | -0.008 | 10 |
| abcd | Attention problems | Leaky covariate regression | 400 | -0.036 | -0.110 | -0.016 | 10 |
| abcd | Attention problems | Leaky feature selection | 100 | 0.760 | 0.544 | 1.014 | 10 |
| abcd | Attention problems | Leaky feature selection | 200 | 0.630 | 0.497 | 0.840 | 10 |
| abcd | Attention problems | Leaky feature selection | 300 | 0.572 | 0.459 | 0.778 | 10 |
| abcd | Attention problems | Leaky feature selection | 400 | 0.534 | 0.385 | 0.646 | 10 |
| abcd | Attention problems | Leaky site correction | 100 | -0.004 | -0.053 | 0.055 | 10 |
| abcd | Attention problems | Leaky site correction | 200 | -0.001 | -0.041 | 0.021 | 10 |
| abcd | Attention problems | Leaky site correction | 300 | -0.009 | -0.043 | 0.007 | 10 |
| abcd | Attention problems | Leaky site correction | 400 | -0.015 | -0.035 | 0.004 | 10 |
| abcd | Attention problems | Subject leakage (20%) | 100 | 0.328 | 0.201 | 0.442 | 10 |
| abcd | Attention problems | Subject leakage (20%) | 200 | 0.275 | 0.212 | 0.377 | 10 |
| abcd | Attention problems | Subject leakage (20%) | 300 | 0.290 | 0.237 | 0.397 | 10 |
| abcd | Attention problems | Subject leakage (20%) | 400 | 0.286 | 0.244 | 0.334 | 10 |
| abcd | Matrix reasoning | Family leakage | 100 | 0.008 | -0.087 | 0.049 | 10 |
| abcd | Matrix reasoning | Family leakage | 200 | -0.005 | -0.052 | 0.022 | 10 |
| abcd | Matrix reasoning | Family leakage | 300 | -0.006 | -0.029 | 0.016 | 10 |
| abcd | Matrix reasoning | Family leakage | 400 | -0.000 | -0.017 | 0.037 | 10 |
| abcd | Matrix reasoning | Leaky covariate regression | 100 | -0.044 | -0.145 | 0.078 | 10 |
| abcd | Matrix reasoning | Leaky covariate regression | 200 | -0.040 | -0.107 | 0.006 | 10 |
| abcd | Matrix reasoning | Leaky covariate regression | 300 | -0.049 | -0.108 | 0.015 | 10 |
| abcd | Matrix reasoning | Leaky covariate regression | 400 | -0.055 | -0.080 | -0.012 | 10 |
| abcd | Matrix reasoning | Leaky feature selection | 100 | 0.777 | 0.641 | 1.017 | 10 |
| abcd | Matrix reasoning | Leaky feature selection | 200 | 0.744 | 0.449 | 0.791 | 10 |
| abcd | Matrix reasoning | Leaky feature selection | 300 | 0.634 | 0.309 | 0.691 | 10 |
| abcd | Matrix reasoning | Leaky feature selection | 400 | 0.591 | 0.171 | 0.666 | 10 |
| abcd | Matrix reasoning | Leaky site correction | 100 | -0.025 | -0.047 | 0.035 | 10 |
| abcd | Matrix reasoning | Leaky site correction | 200 | -0.028 | -0.074 | 0.015 | 10 |
| abcd | Matrix reasoning | Leaky site correction | 300 | -0.027 | -0.061 | -0.012 | 10 |
| abcd | Matrix reasoning | Leaky site correction | 400 | -0.033 | -0.064 | 0.007 | 10 |
| abcd | Matrix reasoning | Subject leakage (20%) | 100 | 0.352 | 0.295 | 0.464 | 10 |
| abcd | Matrix reasoning | Subject leakage (20%) | 200 | 0.310 | 0.232 | 0.391 | 10 |
| abcd | Matrix reasoning | Subject leakage (20%) | 300 | 0.294 | 0.241 | 0.337 | 10 |
| abcd | Matrix reasoning | Subject leakage (20%) | 400 | 0.306 | 0.208 | 0.332 | 10 |
| hbn | Age | Leaky covariate regression | 100 | -0.037 | -0.096 | 0.028 | 10 |
| hbn | Age | Leaky covariate regression | 200 | -0.025 | -0.057 | -0.001 | 10 |
| hbn | Age | Leaky covariate regression | 300 | -0.016 | -0.050 | -0.004 | 10 |
| hbn | Age | Leaky covariate regression | 400 | -0.020 | -0.045 | 0.001 | 10 |
| hbn | Age | Leaky feature selection | 100 | 0.274 | 0.128 | 0.334 | 10 |
| hbn | Age | Leaky feature selection | 200 | 0.127 | 0.098 | 0.189 | 10 |
| hbn | Age | Leaky feature selection | 300 | 0.096 | 0.051 | 0.122 | 10 |
| hbn | Age | Leaky feature selection | 400 | 0.069 | 0.042 | 0.100 | 10 |
| hbn | Age | Leaky site correction | 100 | -0.003 | -0.063 | 0.025 | 10 |
| hbn | Age | Leaky site correction | 200 | -0.001 | -0.014 | 0.008 | 10 |
| hbn | Age | Leaky site correction | 300 | -0.000 | -0.018 | 0.005 | 10 |
| hbn | Age | Leaky site correction | 400 | 0.001 | -0.006 | 0.003 | 10 |
| hbn | Age | Subject leakage (20%) | 100 | 0.130 | 0.050 | 0.181 | 10 |
| hbn | Age | Subject leakage (20%) | 200 | 0.082 | 0.070 | 0.120 | 10 |
| hbn | Age | Subject leakage (20%) | 300 | 0.070 | 0.062 | 0.096 | 10 |
| hbn | Age | Subject leakage (20%) | 400 | 0.071 | 0.055 | 0.086 | 10 |
| hbn | Attention problems | Leaky covariate regression | 100 | 0.003 | -0.133 | 0.053 | 10 |
| hbn | Attention problems | Leaky covariate regression | 200 | -0.014 | -0.070 | 0.036 | 10 |
| hbn | Attention problems | Leaky covariate regression | 300 | -0.024 | -0.075 | 0.014 | 10 |
| hbn | Attention problems | Leaky covariate regression | 400 | -0.018 | -0.062 | 0.013 | 10 |
| hbn | Attention problems | Leaky feature selection | 100 | 0.844 | 0.626 | 0.970 | 10 |
| hbn | Attention problems | Leaky feature selection | 200 | 0.756 | 0.594 | 0.880 | 10 |
| hbn | Attention problems | Leaky feature selection | 300 | 0.687 | 0.635 | 0.860 | 10 |
| hbn | Attention problems | Leaky feature selection | 400 | 0.676 | 0.488 | 0.852 | 10 |
| hbn | Attention problems | Leaky site correction | 100 | 0.010 | -0.050 | 0.038 | 10 |
| hbn | Attention problems | Leaky site correction | 200 | 0.000 | -0.016 | 0.019 | 10 |
| hbn | Attention problems | Leaky site correction | 300 | -0.000 | -0.011 | 0.014 | 10 |
| hbn | Attention problems | Leaky site correction | 400 | 0.003 | -0.005 | 0.012 | 10 |
| hbn | Attention problems | Subject leakage (20%) | 100 | 0.394 | 0.294 | 0.557 | 10 |
| hbn | Attention problems | Subject leakage (20%) | 200 | 0.361 | 0.340 | 0.426 | 10 |
| hbn | Attention problems | Subject leakage (20%) | 300 | 0.357 | 0.277 | 0.426 | 10 |
| hbn | Attention problems | Subject leakage (20%) | 400 | 0.354 | 0.268 | 0.377 | 10 |
| hbn | Matrix reasoning | Leaky covariate regression | 100 | -0.194 | -0.335 | -0.047 | 10 |
| hbn | Matrix reasoning | Leaky covariate regression | 200 | -0.184 | -0.258 | -0.122 | 10 |
| hbn | Matrix reasoning | Leaky covariate regression | 300 | -0.184 | -0.244 | -0.121 | 10 |
| hbn | Matrix reasoning | Leaky covariate regression | 400 | -0.189 | -0.219 | -0.128 | 10 |
| hbn | Matrix reasoning | Leaky feature selection | 100 | 0.617 | 0.375 | 0.806 | 10 |
| hbn | Matrix reasoning | Leaky feature selection | 200 | 0.399 | 0.291 | 0.544 | 10 |
| hbn | Matrix reasoning | Leaky feature selection | 300 | 0.303 | 0.209 | 0.409 | 10 |
| hbn | Matrix reasoning | Leaky feature selection | 400 | 0.253 | 0.189 | 0.296 | 10 |
| hbn | Matrix reasoning | Leaky site correction | 100 | -0.007 | -0.098 | 0.026 | 10 |
| hbn | Matrix reasoning | Leaky site correction | 200 | -0.000 | -0.020 | 0.008 | 10 |
| hbn | Matrix reasoning | Leaky site correction | 300 | -0.003 | -0.019 | 0.001 | 10 |
| hbn | Matrix reasoning | Leaky site correction | 400 | -0.007 | -0.014 | 0.001 | 10 |
| hbn | Matrix reasoning | Subject leakage (20%) | 100 | 0.278 | 0.172 | 0.379 | 10 |
| hbn | Matrix reasoning | Subject leakage (20%) | 200 | 0.183 | 0.123 | 0.267 | 10 |
| hbn | Matrix reasoning | Subject leakage (20%) | 300 | 0.155 | 0.108 | 0.228 | 10 |
| hbn | Matrix reasoning | Subject leakage (20%) | 400 | 0.117 | 0.092 | 0.185 | 10 |
| hcpd | Age | Family leakage | 100 | 0.003 | -0.019 | 0.027 | 10 |
| hcpd | Age | Family leakage | 200 | 0.000 | -0.017 | 0.009 | 10 |
| hcpd | Age | Family leakage | 300 | 0.002 | -0.001 | 0.006 | 10 |
| hcpd | Age | Family leakage | 400 | -0.001 | -0.007 | 0.010 | 10 |
| hcpd | Age | Leaky covariate regression | 100 | -0.023 | -0.142 | 0.008 | 10 |
| hcpd | Age | Leaky covariate regression | 200 | -0.034 | -0.058 | -0.007 | 10 |
| hcpd | Age | Leaky covariate regression | 300 | -0.028 | -0.041 | -0.015 | 10 |
| hcpd | Age | Leaky covariate regression | 400 | -0.024 | -0.035 | -0.016 | 10 |
| hcpd | Age | Leaky feature selection | 100 | 0.145 | 0.079 | 0.255 | 10 |
| hcpd | Age | Leaky feature selection | 200 | 0.073 | 0.046 | 0.094 | 10 |
| hcpd | Age | Leaky feature selection | 300 | 0.055 | 0.028 | 0.070 | 10 |
| hcpd | Age | Leaky feature selection | 400 | 0.038 | 0.028 | 0.049 | 10 |
| hcpd | Age | Leaky site correction | 100 | -0.010 | -0.039 | 0.012 | 10 |
| hcpd | Age | Leaky site correction | 200 | -0.000 | -0.017 | 0.003 | 10 |
| hcpd | Age | Leaky site correction | 300 | 0.001 | -0.002 | 0.005 | 10 |
| hcpd | Age | Leaky site correction | 400 | 0.001 | -0.003 | 0.007 | 10 |
| hcpd | Age | Subject leakage (20%) | 100 | 0.074 | 0.033 | 0.116 | 10 |
| hcpd | Age | Subject leakage (20%) | 200 | 0.059 | 0.039 | 0.074 | 10 |
| hcpd | Age | Subject leakage (20%) | 300 | 0.050 | 0.038 | 0.065 | 10 |
| hcpd | Age | Subject leakage (20%) | 400 | 0.046 | 0.034 | 0.067 | 10 |
| hcpd | Attention problems | Family leakage | 100 | 0.007 | -0.070 | 0.052 | 10 |
| hcpd | Attention problems | Family leakage | 200 | 0.008 | -0.006 | 0.055 | 10 |
| hcpd | Attention problems | Family leakage | 300 | 0.007 | -0.017 | 0.035 | 10 |
| hcpd | Attention problems | Family leakage | 400 | 0.010 | -0.023 | 0.055 | 10 |
| hcpd | Attention problems | Leaky covariate regression | 100 | -0.035 | -0.130 | 0.028 | 10 |
| hcpd | Attention problems | Leaky covariate regression | 200 | -0.062 | -0.137 | -0.000 | 10 |
| hcpd | Attention problems | Leaky covariate regression | 300 | -0.064 | -0.108 | -0.021 | 10 |
| hcpd | Attention problems | Leaky covariate regression | 400 | -0.061 | -0.104 | -0.044 | 10 |
| hcpd | Attention problems | Leaky feature selection | 100 | 0.749 | 0.619 | 0.938 | 10 |
| hcpd | Attention problems | Leaky feature selection | 200 | 0.651 | 0.481 | 0.785 | 10 |
| hcpd | Attention problems | Leaky feature selection | 300 | 0.561 | 0.439 | 0.677 | 10 |
| hcpd | Attention problems | Leaky feature selection | 400 | 0.504 | 0.432 | 0.563 | 10 |
| hcpd | Attention problems | Leaky site correction | 100 | 0.003 | -0.056 | 0.045 | 10 |
| hcpd | Attention problems | Leaky site correction | 200 | -0.003 | -0.037 | 0.021 | 10 |
| hcpd | Attention problems | Leaky site correction | 300 | 0.001 | -0.007 | 0.012 | 10 |
| hcpd | Attention problems | Leaky site correction | 400 | 0.003 | -0.002 | 0.015 | 10 |
| hcpd | Attention problems | Subject leakage (20%) | 100 | 0.328 | 0.275 | 0.404 | 10 |
| hcpd | Attention problems | Subject leakage (20%) | 200 | 0.284 | 0.182 | 0.388 | 10 |
| hcpd | Attention problems | Subject leakage (20%) | 300 | 0.293 | 0.244 | 0.350 | 10 |
| hcpd | Attention problems | Subject leakage (20%) | 400 | 0.303 | 0.246 | 0.328 | 10 |
| hcpd | Matrix reasoning | Family leakage | 100 | 0.020 | -0.049 | 0.090 | 10 |
| hcpd | Matrix reasoning | Family leakage | 200 | 0.012 | -0.012 | 0.038 | 10 |
| hcpd | Matrix reasoning | Family leakage | 300 | 0.014 | -0.018 | 0.032 | 10 |
| hcpd | Matrix reasoning | Family leakage | 400 | 0.007 | -0.007 | 0.027 | 10 |
| hcpd | Matrix reasoning | Leaky covariate regression | 100 | -0.129 | -0.307 | -0.025 | 10 |
| hcpd | Matrix reasoning | Leaky covariate regression | 200 | -0.148 | -0.175 | -0.093 | 10 |
| hcpd | Matrix reasoning | Leaky covariate regression | 300 | -0.106 | -0.143 | -0.088 | 10 |
| hcpd | Matrix reasoning | Leaky covariate regression | 400 | -0.093 | -0.105 | -0.086 | 10 |
| hcpd | Matrix reasoning | Leaky feature selection | 100 | 0.363 | 0.228 | 0.686 | 10 |
| hcpd | Matrix reasoning | Leaky feature selection | 200 | 0.299 | 0.168 | 0.377 | 10 |
| hcpd | Matrix reasoning | Leaky feature selection | 300 | 0.204 | 0.166 | 0.269 | 10 |
| hcpd | Matrix reasoning | Leaky feature selection | 400 | 0.183 | 0.162 | 0.203 | 10 |
| hcpd | Matrix reasoning | Leaky site correction | 100 | 0.003 | -0.039 | 0.040 | 10 |
| hcpd | Matrix reasoning | Leaky site correction | 200 | -0.010 | -0.028 | 0.006 | 10 |
| hcpd | Matrix reasoning | Leaky site correction | 300 | -0.012 | -0.019 | -0.004 | 10 |
| hcpd | Matrix reasoning | Leaky site correction | 400 | -0.011 | -0.016 | -0.007 | 10 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 100 | 0.255 | 0.153 | 0.296 | 10 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 200 | 0.189 | 0.158 | 0.223 | 10 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 300 | 0.162 | 0.147 | 0.206 | 10 |
| hcpd | Matrix reasoning | Subject leakage (20%) | 400 | 0.152 | 0.136 | 0.182 | 10 |
| pnc | Age | Leaky covariate regression | 100 | -0.062 | -0.135 | 0.040 | 10 |
| pnc | Age | Leaky covariate regression | 200 | -0.024 | -0.062 | 0.013 | 10 |
| pnc | Age | Leaky covariate regression | 300 | -0.012 | -0.042 | 0.001 | 10 |
| pnc | Age | Leaky covariate regression | 400 | -0.005 | -0.031 | 0.006 | 10 |
| pnc | Age | Leaky feature selection | 100 | 0.414 | 0.342 | 0.568 | 10 |
| pnc | Age | Leaky feature selection | 200 | 0.278 | 0.246 | 0.405 | 10 |
| pnc | Age | Leaky feature selection | 300 | 0.227 | 0.203 | 0.268 | 10 |
| pnc | Age | Leaky feature selection | 400 | 0.192 | 0.157 | 0.246 | 10 |
| pnc | Age | Subject leakage (20%) | 100 | 0.175 | 0.125 | 0.284 | 10 |
| pnc | Age | Subject leakage (20%) | 200 | 0.143 | 0.120 | 0.206 | 10 |
| pnc | Age | Subject leakage (20%) | 300 | 0.136 | 0.115 | 0.155 | 10 |
| pnc | Age | Subject leakage (20%) | 400 | 0.122 | 0.096 | 0.145 | 10 |
| pnc | Attention problems | Leaky covariate regression | 100 | -0.042 | -0.266 | 0.034 | 10 |
| pnc | Attention problems | Leaky covariate regression | 200 | -0.051 | -0.111 | 0.005 | 10 |
| pnc | Attention problems | Leaky covariate regression | 300 | -0.051 | -0.090 | -0.012 | 10 |
| pnc | Attention problems | Leaky covariate regression | 400 | -0.025 | -0.123 | -0.005 | 10 |
| pnc | Attention problems | Leaky feature selection | 100 | 0.802 | 0.488 | 1.015 | 10 |
| pnc | Attention problems | Leaky feature selection | 200 | 0.736 | 0.578 | 0.880 | 10 |
| pnc | Attention problems | Leaky feature selection | 300 | 0.673 | 0.564 | 0.821 | 10 |
| pnc | Attention problems | Leaky feature selection | 400 | 0.654 | 0.508 | 0.734 | 10 |
| pnc | Attention problems | Subject leakage (20%) | 100 | 0.403 | 0.214 | 0.547 | 10 |
| pnc | Attention problems | Subject leakage (20%) | 200 | 0.368 | 0.264 | 0.433 | 10 |
| pnc | Attention problems | Subject leakage (20%) | 300 | 0.345 | 0.300 | 0.407 | 10 |
| pnc | Attention problems | Subject leakage (20%) | 400 | 0.328 | 0.243 | 0.401 | 10 |
| pnc | Matrix reasoning | Leaky covariate regression | 100 | -0.080 | -0.138 | 0.015 | 10 |
| pnc | Matrix reasoning | Leaky covariate regression | 200 | -0.048 | -0.134 | 0.003 | 10 |
| pnc | Matrix reasoning | Leaky covariate regression | 300 | -0.042 | -0.124 | -0.014 | 10 |
| pnc | Matrix reasoning | Leaky covariate regression | 400 | -0.059 | -0.145 | -0.022 | 10 |
| pnc | Matrix reasoning | Leaky feature selection | 100 | 0.638 | 0.503 | 0.866 | 10 |
| pnc | Matrix reasoning | Leaky feature selection | 200 | 0.556 | 0.394 | 0.668 | 10 |
| pnc | Matrix reasoning | Leaky feature selection | 300 | 0.483 | 0.337 | 0.528 | 10 |
| pnc | Matrix reasoning | Leaky feature selection | 400 | 0.404 | 0.301 | 0.533 | 10 |
| pnc | Matrix reasoning | Subject leakage (20%) | 100 | 0.320 | 0.200 | 0.382 | 10 |
| pnc | Matrix reasoning | Subject leakage (20%) | 200 | 0.287 | 0.202 | 0.344 | 10 |
| pnc | Matrix reasoning | Subject leakage (20%) | 300 | 0.243 | 0.174 | 0.278 | 10 |
| pnc | Matrix reasoning | Subject leakage (20%) | 400 | 0.246 | 0.202 | 0.295 | 10 |

## Baseline strength vs leakage effect (sheet `figure_s1`, ridge): Spearman rank correlation between gold-standard median r and delta r across dataset x phenotype cells

| leakage_type | n_cells | spearman_rho(gold r, delta r) |
|---|---|---|
| Leaky feature selection | 12 | -0.685 |
| Subject leakage (20%) | 12 | -0.699 |
| Leaky covariate regression | 12 | 0.063 |

## C06 check (sheet `figure_s1`, ridge): per dataset, phenotype with the lowest gold-standard median r vs phenotype with the largest delta r

| leakage_type | dataset | lowest_gold_r_phenotype | largest_delta_r_phenotype | same |
|---|---|---|---|---|
| Leaky feature selection | abcd | Attention problems | Attention problems | yes |
| Leaky feature selection | hbn | Attention problems | Attention problems | yes |
| Leaky feature selection | hcpd | Attention problems | Attention problems | yes |
| Leaky feature selection | pnc | Attention problems | Attention problems | yes |
| Subject leakage (20%) | abcd | Attention problems | Attention problems | yes |
| Subject leakage (20%) | hbn | Attention problems | Attention problems | yes |
| Subject leakage (20%) | hcpd | Attention problems | Attention problems | yes |
| Subject leakage (20%) | pnc | Attention problems | Attention problems | yes |

## C05 check (sheet `figure_s4`): Spearman rank correlation between family fraction and delta of medians (family leakage - no leakage), per phenotype

| pheno | n_fractions | spearman_rho(fraction, delta median r) | delta_at_0.3 | delta_at_1.0 |
|---|---|---|---|---|
| age | 8 | 0.667 | 0.001 | 0.007 |
| attn | 8 | 0.857 | -0.000 | 0.007 |
| mr | 8 | 0.786 | -0.000 | 0.003 |

## C07 check (sheets `figure_9`, `figure_s9`): SD across the 10 resamples of (a) single-run delta r for one CV seed (median of this SD over the 10 seeds) and (b) delta r of medians over 10 CV seeds; count of dataset x phenotype x N combinations where (b) < (a). Both SDs use 10 values.

| leakage_type | n_combinations | n_median_of_10_sd_smaller |
|---|---|---|
| Family leakage | 24 | 24 |
| Leaky covariate regression | 48 | 44 |
| Leaky feature selection | 48 | 44 |
| Leaky site correction | 36 | 30 |
| Subject leakage (20%) | 48 | 48 |
| All five | 204 | 190 |

### C07 check: delta r of medians over 10 CV seeds (sheet `figure_s9`), all datasets, phenotypes, N and resamples

| leakage_type | n_resample_values | n_at_or_below_0 | min_delta_r_of_medians |
|---|---|---|---|
| Leaky feature selection | 480 | 0 | 0.028 |
| Subject leakage (20%) | 480 | 0 | 0.033 |

### C07 check: single-run delta r range (max - min over 100 evaluations, sheet `figure_9`) larger at N = 100 than at N = 400

| n_combinations | n_range_N100_gt_N400 |
|---|---|
| 51 | 51 |

## C11 check (sheet `figure_s1`, ridge): No covariate regression, delta r vs delta q2 per dataset x phenotype cell

| dataset | pheno | delta_r | delta_q2 | opposite_signs_both_abs_ge_0.01 |
|---|---|---|---|---|
| abcd | Age | -0.008 | -0.004 | no |
| abcd | Attention problems | 0.039 | 0.017 | no |
| abcd | Matrix reasoning | 0.007 | 0.005 | no |
| hbn | Age | 0.007 | 0.010 | no |
| hbn | Attention problems | 0.045 | 0.038 | no |
| hbn | Matrix reasoning | 0.050 | -0.000 | no |
| hcpd | Age | 0.063 | 0.112 | no |
| hcpd | Attention problems | 0.047 | -0.076 | yes |
| hcpd | Matrix reasoning | 0.050 | 0.008 | no |
| pnc | Age | 0.037 | 0.049 | no |
| pnc | Attention problems | 0.019 | -0.023 | yes |
| pnc | Matrix reasoning | 0.020 | -0.019 | yes |

