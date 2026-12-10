# Supplementary Figure 7: Similarity of coefficients across all pipelines

- **Source**: Supplementary Figure 7, Supplementary Information section S4 (MOESM1 p. 8)
- **Caption**: "Supplementary Figure 7. Similarity of coefficients across all pipelines, averaged over 100 random seeds, related to Figure 8. For each pair of the 13 pipelines, we computed the correlation between their coefficients. Missing values (i.e., no site information in PNC) are shown in black. ABCD: Adolescent Brain Cognitive Development; HBN: Healthy Brain Network; HCPD: Human Connectome Project Development; PNC: Philadelphia Neurodevelopmental Cohort."
- **Screenshot**: supp_figure7.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (every cell carries a printed 2-decimal value); the full matrices are also recomputed from the paper's Source Data (sheet `figure_s7`) in `../results/source_data_check.md`
- **Reading confidence**: high
- **Plot kind**: heatmap, 4 rows (datasets) × 3 columns (phenotypes), each an 11 × 11 matrix
- **Axes**: X and Y = pipeline (categorical, 11 pipelines in the order gold standard, no covariate regression, no site correction, no site or covariate, leaky covariate regression, family leakage, leaky feature selection, leaky site correction, subject leakage 5%/10%/20%); colour = r_coef (unitless, scale: linear, 0–1)

## Selected cells (printed values, ABCD and HCPD)
| Dataset | Phenotype | gold vs no covariate regression | gold vs leaky feature selection | no covariate regression vs leaky feature selection |
|---|---|---|---|---|
| ABCD | Age | 0.82 | 0.72 | 0.74 |
| ABCD | Attention problems | 0.76 | 0.64 | 0.81 |
| ABCD | Matrix reasoning | 0.68 | 0.58 | 0.79 |
| HCPD | Age | 0.49 | 0.55 | 0.84 |
| HCPD | Attention problems | 0.74 | 0.66 | 0.77 |
| HCPD | Matrix reasoning | 0.47 | 0.48 | 0.77 |

Recomputed from Source Data, the "no covariate regression vs leaky feature selection" cell ranges 0.684–0.917 over the 12 dataset × phenotype matrices (ARA-computed from the matrices in `../results/source_data_check.md`); the paper reports «median rcoef = 0.68–0.92» (p. 5).

## Trend summary
Pipelines that keep covariate regression cluster together (r_coef ≈0.85–1), as do the two pipelines that omit it. Leaky feature selection is closer to the no-covariate-regression pipelines than to the gold standard in most panels. HBN family leakage and PNC site/family rows are black (not available).

## Discrepancy
The caption says "each pair of the 13 pipelines", but each matrix has 11 rows and the main text says «each pair of 11 analysis pipelines» (p. 5). Recorded as D07 in `../results/discrepancies.md`.

## Claims supported
C08
