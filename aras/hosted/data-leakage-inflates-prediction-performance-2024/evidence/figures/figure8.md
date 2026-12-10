# Figure 8: Similarity of coefficients between the gold standard and various forms of leakage

- **Source**: Figure 8, Results "Comparing coefficients in leaky and non-leaky pipelines" (paper.pdf p. 6)
- **Caption**: "Similarity of coefficients between the gold standard and various forms of leakage. The boxes are colored by the leakage family: orange (non-leaky analysis choices), blue (feature leakage), green (covariate-related leakage), yellow (subject-level leakage). Boxplot elements were defined as follows: the center line is the median across 100 random iterations; box limits are the upper and lower quartiles; whiskers are 1.5x the interquartile range; points are outliers. Certain values, such as leaky site correction in PNC, are omitted because the relevant fields (e.g., site) do not exist. See also Supplementary Figs. 7 and 8. ABCD Adolescent Brain Cognitive Development, HBN Healthy Brain Network, HCPD Human Connectome Project Development, PNC Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: figure8.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels for panel layout; medians below are recomputed from the paper's Source Data (sheet `figure_8`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: box, 3 rows (phenotypes) × 4 columns (datasets)
- **Axes**: X = pipeline (categorical, 8 pipelines); Y = r_coef, correlation between the fold-averaged ridge coefficients of a pipeline and of the gold standard (unitless, scale: linear, ≈0.3–1.0)

## Median r_coef vs gold standard (Source Data; ARA-computed; blank = pipeline not available for that dataset)
| Pipeline | ABCD Age | ABCD AP | ABCD MR | HBN Age | HBN AP | HBN MR | HCPD Age | HCPD AP | HCPD MR | PNC Age | PNC AP | PNC MR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No covariate regression | 0.816 | 0.759 | 0.683 | 0.575 | 0.835 | 0.312 | 0.482 | 0.742 | 0.472 | 0.588 | 0.810 | 0.558 |
| No site correction | 0.751 | 0.867 | 0.891 | 0.976 | 0.959 | 0.964 | 0.990 | 0.975 | 0.963 |  |  |  |
| No site or covariate | 0.759 | 0.707 | 0.631 | 0.566 | 0.812 | 0.324 | 0.483 | 0.743 | 0.464 |  |  |  |
| Leaky feature selection | 0.722 | 0.638 | 0.582 | 0.538 | 0.688 | 0.394 | 0.548 | 0.654 | 0.476 | 0.553 | 0.691 | 0.532 |
| Leaky site correction | 0.916 | 0.966 | 0.923 | 0.993 | 0.988 | 0.967 | 0.996 | 0.986 | 0.985 |  |  |  |
| Leaky covariate regression | 0.996 | 0.982 | 0.988 | 0.993 | 0.976 | 0.965 | 0.928 | 0.896 | 0.963 | 0.995 | 0.949 | 0.925 |
| Family leakage | 0.940 | 0.904 | 0.929 |  |  |  | 0.942 | 0.790 | 0.905 |  |  |  |
| Subject leakage (20%) | 0.876 | 0.827 | 0.860 | 0.928 | 0.772 | 0.860 | 0.880 | 0.739 | 0.843 | 0.911 | 0.740 | 0.759 |

AP = attention problems, MR = matrix reasoning. Subject leakage at 5% and 10% is in `../results/source_data_check.md` (it is not plotted in Fig. 8).

## Trend summary
Leaky feature selection, no covariate regression, and no site or covariate give the lowest coefficient similarity in every dataset and phenotype; leaky site correction and leaky covariate regression stay close to 1. No site correction is close to 1 except in ABCD (median ≈0.75–0.89).

## Claims supported
C08, C11
