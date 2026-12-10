# Figure 3: Prediction performance in HCPD of leaky feature selection, compared to the gold standard

- **Source**: Figure 3, Results "Feature leakage" (paper.pdf p. 3)
- **Caption**: "Prediction performance in HCPD of leaky feature selection, compared to the gold standard. Rows represent different leakage types, and columns show different phenotypes. The black bar represents the median performance of the gold standard models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. See also Supplementary Fig. 1. HCPD Human Connectome Project Development."
- **Screenshot**: figure3.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed r_med labels); per-pipeline medians below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 2 rows × 3 columns
- **Axes**: X = Pearson's r (unitless, scale: linear; ≈0.78–0.85 age, ≈−0.12–0.55 attention problems, ≈0.22–0.52 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median r)
| Phenotype | r_med (printed) |
|---|---|
| Age | 0.80 |
| Attention problems | 0.01 |
| Matrix reasoning | 0.30 |

## Median r per pipeline (Source Data sheet `figure_3`, 100 seeds per cell; ARA-computed)
| Pipeline | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.798 | 0.014 | 0.296 |
| Leaky feature selection | 0.829 | 0.484 | 0.467 |

## Trend summary
The leaky-feature-selection distribution lies entirely to the right of the gold-standard bar for every phenotype. The shift is small for age (≈+0.03) and large for attention problems (from ≈0.01 to ≈0.48), the phenotype with the weakest gold-standard performance.

## Claims supported
C01, C06
