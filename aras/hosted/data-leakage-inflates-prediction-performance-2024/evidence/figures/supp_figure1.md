# Supplementary Figure 1: Evaluation of leakage in HCPD with a metric of q²

- **Source**: Supplementary Figure 1, Supplementary Information section S2 (MOESM1 p. 2)
- **Caption**: "Supplementary Figure 1. Evaluation of leakage in HCPD with a metric of q2, related to Figures 2-5. Rows represent different leakage types, and columns show different phenotypes. The black bar represents the median performance of the "gold standard" models across random iterations, and the histograms show prediction performance across 100 iterations of 5-fold cross-validation. HCPD: Human Connectome Project Development."
- **Screenshot**: supp_figure1.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed q²_med labels); per-pipeline medians below are recomputed from the paper's Source Data (sheet `figure_s1`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 11 rows × 3 columns
- **Axes**: X = q² = 1 − Σ(y − y_pred)²/Σ(y − ȳ)² (unitless, scale: linear; ≈0.55–0.80 age, ≈−0.50–0.30 attention problems, ≈−0.20–0.28 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median q²)
| Phenotype | q²_med (printed) |
|---|---|
| Age | 0.63 |
| Attention problems | -0.13 |
| Matrix reasoning | 0.08 |

## Median q² per pipeline, HCPD (Source Data sheet `figure_s1`, ridge; ARA-computed)
| Pipeline | Age | Attention problems | Matrix reasoning |
|---|---|---|---|
| Gold standard | 0.629 | -0.128 | 0.078 |
| No covariate regression | 0.741 | -0.204 | 0.086 |
| No site correction | 0.633 | -0.122 | 0.084 |
| No site or covariate | 0.742 | -0.207 | 0.102 |
| Leaky feature selection | 0.684 | 0.223 | 0.210 |
| Leaky site correction | 0.630 | -0.118 | 0.067 |
| Leaky covariate regression | 0.604 | -0.298 | -0.001 |
| Family leakage | 0.629 | -0.123 | 0.079 |
| Subject leakage (5%) | 0.644 | -0.065 | 0.112 |
| Subject leakage (10%) | 0.663 | -0.023 | 0.141 |
| Subject leakage (20%) | 0.697 | 0.060 | 0.189 |

## Trend summary
Same ordering as the r figures (Figs. 2–5) for the leaky pipelines. The difference between metrics is in the non-leaky choices: omitting covariate regression raises r for attention problems (Fig. 2) but lowers q² (≈−0.13 → ≈−0.20).

## Claims supported
C01, C02, C03, C04, C11
