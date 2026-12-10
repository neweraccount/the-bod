# Figure 10: Evaluation of leakage types in structural connectomes (HCPD DTI) using r

- **Source**: Figure 10, Results "Sensitivity analyses" (paper.pdf p. 8)
- **Caption**: "Evaluation of leakage types for matrix reasoning, attention problems, and age prediction in structural connectomes using r. The rows show different leakage types, and the columns show different phenotypes. The black bar represents the median performance of the gold standard models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. See also Supplementary Fig. 14. HCPD Human Connectome Project Development, DTI diffusion tensor imaging."
- **Screenshot**: figure10.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed r_med labels); medians below are recomputed from the paper's Source Data (sheet `figure_10`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 11 rows × 3 columns, grouped as non-leaky analysis choices / feature leakage / covariate-related leakage / subject-level leakage
- **Axes**: X = Pearson's r (unitless, scale: linear; ≈0.70–0.82 age, ≈−0.10–0.70 attention problems, ≈0.05–0.55 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median r)
| Phenotype | r_med (printed) |
|---|---|
| Age | 0.73 |
| Attention problems | 0.11 |
| Matrix reasoning | 0.34 |

## Median r per pipeline (Source Data sheet `figure_10`, HCPD DTI, ridge; ARA-computed)
| Pipeline | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.731 | 0.107 | 0.341 |
| No covariate regression | 0.784 | 0.111 | 0.271 |
| No site correction | 0.735 | 0.088 | 0.366 |
| No site or covariate | 0.788 | 0.112 | 0.279 |
| Leaky feature selection | 0.806 | 0.675 | 0.515 |
| Leaky site correction | 0.729 | 0.100 | 0.332 |
| Leaky covariate regression | 0.728 | 0.068 | 0.345 |
| Family leakage | 0.732 | 0.111 | 0.347 |
| Subject leakage (5%) | 0.748 | 0.190 | 0.376 |
| Subject leakage (10%) | 0.762 | 0.258 | 0.394 |
| Subject leakage (20%) | 0.785 | 0.374 | 0.423 |

The Source Data sheet also contains two z-scoring pipelines that the paper does not show (see `../results/discrepancies.md`, D14).

## Trend summary
As with functional connectomes, leaky feature selection and subject leakage give the largest rightward shifts (attention problems ≈0.11 → ≈0.68 under feature leakage). Unlike the functional-connectome case, omitting covariate regression lowers r for matrix reasoning (≈0.34 → ≈0.27), and leaky covariate regression has only a small effect.

## Claims supported
C10
