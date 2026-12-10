# Figure 5: Prediction performance in HCPD of subject-level forms of leakage

- **Source**: Figure 5, Results "Subject-level leakage" (paper.pdf p. 4)
- **Caption**: "Prediction performance in HCPD of subject-level forms of leakage. These included family leakage and subject leakage at three different levels. Rows represent different leakage types, and columns show different phenotypes. The black bar represents the median performance of the gold standard models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. See also Supplementary Fig. 1. HCPD Human Connectome Project Development."
- **Screenshot**: figure5.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed r_med labels); per-pipeline medians below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 5 rows × 3 columns
- **Axes**: X = Pearson's r (unitless, scale: linear; ≈0.78–0.88 age, ≈−0.15–0.60 attention problems, ≈0.22–0.53 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median r)
| Phenotype | r_med (printed) |
|---|---|
| Age | 0.80 |
| Attention problems | 0.01 |
| Matrix reasoning | 0.30 |

## Median r per pipeline (Source Data sheet `figure_5`, 100 seeds per cell; ARA-computed)
| Pipeline | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.798 | 0.014 | 0.296 |
| Family leakage | 0.798 | 0.033 | 0.297 |
| Subject leakage (5%) | 0.807 | 0.110 | 0.342 |
| Subject leakage (10%) | 0.817 | 0.186 | 0.378 |
| Subject leakage (20%) | 0.837 | 0.290 | 0.435 |

## Trend summary
Family leakage sits on the gold-standard bar for age and matrix reasoning and slightly to its right for attention problems. Subject leakage shifts the distribution to the right, monotonically with the duplicated fraction (5% < 10% < 20%) in all three phenotypes; the shift is largest for attention problems.

## Claims supported
C02, C05, C06
