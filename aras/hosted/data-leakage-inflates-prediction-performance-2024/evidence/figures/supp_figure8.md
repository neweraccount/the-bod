# Supplementary Figure 8: Subnetwork-level rank correlations for number of selected features

- **Source**: Supplementary Figure 8, Supplementary Information section S4 (MOESM1 p. 9)
- **Caption**: "Supplementary Figure 8. Subnetwork-level rank correlations for number of selected features, related to Figure 8. The boxes are colored by the leakage family: black (gold standard), orange (non-leaky analysis choices), blue (feature leakage), green (covariate-related leakage), yellow (subject-level leakage). To compare the gold standard features to features from the other pipelines, we calculated the rank correlation between the number of features in each subnetwork (adjusted for subnetwork size). Boxplot elements were defined as follows: the center line is the median of the rank correlation across 100 random iterations; box limits are the upper and lower quartiles; whiskers are 1.5x the interquartile range; points are outliers. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure8.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels for layout; medians below are recomputed from the paper's Source Data (sheet `figure_s8`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: box, 3 rows (phenotypes) × 4 columns (datasets)
- **Axes**: X = pipeline (categorical, 8 pipelines); Y = r_rank,network, Spearman correlation between the size-adjusted number of selected edges in each of the 55 subnetworks for a pipeline and for the gold standard (unitless, scale: linear, ≈0.2–1.0)

## Median r_rank,network vs gold standard (Source Data; ARA-computed; blank = not available)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | HCPD Age | HCPD AP | HCPD MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | 0.789 | 0.883 | 0.750 | 0.449 | 0.777 | 0.341 | 0.442 | 0.726 | 0.560 | 0.285 | 0.709 | 0.503 |
| No site correction | 0.868 | 0.910 | 0.943 | 0.990 | 0.965 | 0.989 | 0.993 | 0.988 | 0.973 |  |  |  |
| No site or covariate | 0.876 | 0.840 | 0.759 | 0.443 | 0.733 | 0.350 | 0.437 | 0.751 | 0.541 |  |  |  |
| Leaky feature selection | 0.850 | 0.823 | 0.745 | 0.412 | 0.629 | 0.408 | 0.428 | 0.743 | 0.463 | 0.250 | 0.573 | 0.492 |
| Leaky site correction | 0.952 | 0.984 | 0.924 | 0.997 | 0.990 | 0.991 | 0.996 | 0.991 | 0.992 |  |  |  |
| Leaky covariate regression | 0.999 | 0.993 | 0.994 | 0.997 | 0.982 | 0.991 | 0.994 | 0.978 | 0.980 | 0.998 | 0.979 | 0.993 |
| Family leakage | 0.984 | 0.963 | 0.966 |  |  |  | 0.970 | 0.854 | 0.937 |  |  |  |
| Subject leakage (20%) | 0.972 | 0.932 | 0.942 | 0.980 | 0.790 | 0.968 | 0.952 | 0.797 | 0.891 | 0.975 | 0.754 | 0.939 |

## Trend summary
Omitting covariate regression and leaky feature selection give the lowest rank correlations (down to ≈0.25 in PNC age); site- and covariate-leakage pipelines stay near 1.

## Note
The caption lists a black (gold standard) box colour, but no gold-standard box is drawn (the gold standard is the reference for every box). Minor; recorded as D20 in `../results/discrepancies.md`.

## Claims supported
C08
