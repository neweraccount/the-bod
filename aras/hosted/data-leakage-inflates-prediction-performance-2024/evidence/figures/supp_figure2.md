# Supplementary Figure 2: Gold standard vs twin leakage in the ABCD twin subset, four models and seven phenotypes

- **Source**: Supplementary Figure 2, Supplementary Information section S3 (MOESM1 p. 3)
- **Caption**: "Supplementary Figure 2. Comparison of prediction performance between the gold standard and twin leakage in the ABCD twin subset, related to Figure 6. Boxplot elements were defined as follows: the center line is the median across 100 random iterations; box limits are the upper and lower quartiles; whiskers are 1.5x the interquartile range; points are outliers. Four models (ridge regression, SVR: support vector regression, CPM: connectome-based predictive modeling, Random Forest) and seven phenotypes were included. In all cases, the median performance was higher for twin leakage compared to the gold standard. AP: Attention CBCL Syndrome Scale Raw Score; MR: WISC-V Matrix Reasoning Total Raw Score; Anx/Dep: Anxiety and Depression CBCL Syndrome Scale Raw Score; Aggression: Aggressive CBCL Syndrome Scale Raw Score; Internal: Internal CBCL Syndrome Scale Raw Score; External: External CBCL Syndrome Scale Raw Score."
- **Screenshot**: supp_figure2.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels for layout; medians below are recomputed from the paper's Source Data (sheet `figure_s2`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: box, 4 panels (models), 7 phenotypes × 2 leakage types per panel
- **Axes**: X = phenotype (categorical); Y = Pearson's r (unitless, scale: linear, ≈−0.1 to 0.25)

## Median r (Source Data sheet `figure_s2`; ARA-computed; Δr = twin leakage − gold standard)
| Phenotype | Ridge gold | Ridge twin | Ridge Δr | SVR gold | SVR twin | SVR Δr | CPM gold | CPM twin | CPM Δr | RF gold | RF twin | RF Δr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Age | 0.164 | 0.208 | 0.044 | 0.186 | 0.241 | 0.055 | 0.161 | 0.194 | 0.033 | 0.083 | 0.100 | 0.017 |
| AP | 0.036 | 0.057 | 0.021 | 0.058 | 0.084 | 0.026 | 0.074 | 0.087 | 0.014 | 0.055 | 0.056 | 0.001 |
| MR | 0.146 | 0.161 | 0.015 | 0.150 | 0.170 | 0.019 | 0.123 | 0.139 | 0.015 | 0.081 | 0.089 | 0.007 |
| Anx/Dep | -0.015 | 0.020 | 0.036 | -0.033 | 0.008 | 0.041 | -0.037 | -0.012 | 0.025 | -0.001 | 0.001 | 0.001 |
| Aggression | -0.043 | -0.005 | 0.038 | -0.041 | 0.005 | 0.045 | 0.022 | 0.048 | 0.026 | 0.026 | 0.027 | 0.001 |
| Internal | -0.038 | 0.003 | 0.041 | -0.043 | 0.005 | 0.049 | 0.025 | 0.047 | 0.022 | 0.024 | 0.030 | 0.006 |
| External | -0.005 | 0.034 | 0.039 | -0.001 | 0.041 | 0.043 | 0.057 | 0.081 | 0.024 | 0.021 | 0.023 | 0.002 |

(Δr is computed from unrounded medians, so it can differ by 0.001 from the difference of the rounded columns.)

## Trend summary
Every one of the 28 model × phenotype medians is higher under twin leakage, matching the caption; the smallest gaps are for the random forest (as low as ≈0.001), the largest for SVR. The SI text says «The effects of leakage were greater for ridge regression and SVR compared to CPM and the Random Forest» (MOESM1 p. 3).

## Claims supported
C05
