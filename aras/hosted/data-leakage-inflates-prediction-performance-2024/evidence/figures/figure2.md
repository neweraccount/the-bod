# Figure 2: Prediction performance in HCPD of the non-leaky pipelines

- **Source**: Figure 2, Results "Performance of non-leaky pipelines" (paper.pdf p. 2)
- **Caption**: "Prediction performance in HCPD of the non-leaky pipelines, including the gold standard, omitting covariate regression, omitting site correction, and omitting both covariate regression and site correction. Rows represent different non-leaky analysis choices, and columns show different phenotypes. The black bar represents the median performance of the gold standard models across random iterations, and the exact value of the bar is shown as the median r, rmed. The histograms show prediction performance across 100 iterations of 5-fold cross-validation. See also Supplementary Fig. 1. HCPD Human Connectome Project Development."
- **Screenshot**: figure2.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed r_med labels); per-pipeline medians below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 4 rows × 3 columns
- **Axes**: X = Pearson's r between observed and predicted phenotype (unitless, scale: linear; panel ranges ≈0.78–0.88 age, ≈−0.13–0.18 attention problems, ≈0.22–0.45 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median r)
| Phenotype | r_med (printed) |
|---|---|
| Age | 0.80 |
| Attention problems | 0.01 |
| Matrix reasoning | 0.30 |

## Median r per pipeline (Source Data sheet `figure_2`, 100 seeds per cell; ARA-computed, see `../results/source_data_check.md`)
| Pipeline | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.798 | 0.014 | 0.296 |
| No covariate regression | 0.861 | 0.061 | 0.346 |
| No site correction | 0.801 | 0.013 | 0.304 |
| No site or covariate | 0.862 | 0.058 | 0.366 |

## Trend summary
Omitting site correction leaves the distributions on top of the gold-standard bar; omitting covariate regression (alone or with site correction) shifts the r distributions to the right for all three phenotypes (for age, from ≈0.80 to ≈0.86). The corresponding q² view is Supplementary Fig. 1, where omitting covariate regression lowers q² for attention problems.

## Claims supported
C11
