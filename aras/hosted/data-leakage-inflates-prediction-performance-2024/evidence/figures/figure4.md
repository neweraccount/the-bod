# Figure 4: Prediction performance in HCPD of covariate-related forms of leakage

- **Source**: Figure 4, Results "Covariate-related leakage" (paper.pdf p. 3)
- **Caption**: "Prediction performance in HCPD of covariate-related forms of leakage, including leaky site correction, and leaky covariate regression. Rows represent different leakage types, and columns show different phenotypes. The black bar represents the median performance of the gold standard models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. See also Supplementary Fig. 1. HCPD Human Connectome Project Development."
- **Screenshot**: figure4.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed r_med labels); per-pipeline medians below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 3 rows × 3 columns
- **Axes**: X = Pearson's r (unitless, scale: linear; ≈0.75–0.83 age, ≈−0.15–0.15 attention problems, ≈0.07–0.35 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median r)
| Phenotype | r_med (printed) |
|---|---|
| Age | 0.80 |
| Attention problems | 0.01 |
| Matrix reasoning | 0.30 |

## Median r per pipeline (Source Data sheet `figure_4`, 100 seeds per cell; ARA-computed)
| Pipeline | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.798 | 0.014 | 0.296 |
| Leaky site correction | 0.799 | 0.018 | 0.283 |
| Leaky covariate regression | 0.777 | -0.046 | 0.204 |

## Trend summary
Leaky site correction overlaps the gold standard in all three phenotypes. Leaky covariate regression shifts the distribution to the left (lower r) in all three phenotypes, most visibly for matrix reasoning (≈0.30 → ≈0.20).

## Claims supported
C03, C04
