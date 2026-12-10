# Figure 6: Prediction performance in ABCD comparing the gold standard to twin/family leakage

- **Source**: Figure 6, Results "Additional family leakage analyses in ABCD" (paper.pdf p. 4)
- **Caption**: "Prediction performance in ABCD comparing the gold standard to twin/family leakage. The black bar represents the median performance of the gold standard models across random iterations, and the histograms show prediction performance across 100 iterations of 20-fold cross-validation. See also Supplementary Figs. 2–4. ABCD Adolescent Brain Cognitive Development."
- **Screenshot**: figure6.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels (printed r_med labels); medians below are recomputed from the paper's Source Data, not read from pixels
- **Reading confidence**: high
- **Plot kind**: histogram (kernel-density style), 2 rows × 3 columns
- **Axes**: X = Pearson's r (unitless, scale: linear; ≈0.11–0.26 age, ≈−0.02–0.09 attention problems, ≈0.09–0.21 matrix reasoning); Y = density (scale: linear)

## Printed labels (gold standard median r)
| Phenotype | r_med (printed) |
|---|---|
| Age | 0.16 |
| Attention problems | 0.04 |
| Matrix reasoning | 0.15 |

## Median r (Source Data sheet `figure_6`, ABCD twin subset, ridge, 100 seeds per cell; ARA-computed)
| Phenotype | Gold standard | Twin leakage | Δr |
|---|---|---|---|
| Age | 0.164 | 0.208 | 0.044 |
| Attention problems | 0.036 | 0.057 | 0.021 |
| Matrix reasoning | 0.146 | 0.161 | 0.015 |

## Trend summary
In the twin-only subset, ignoring twin structure when splitting shifts the r distribution to the right for all three phenotypes; the shift is largest for age.

## Note on fold count
The caption says 20-fold cross-validation, and the code agrees (`family_analysis/run_twin_analysis.py:61` `k = 20`), but the Results text says «we performed 100 iterations of 5-fold cross-validation» (p. 4). Recorded as D04 in `../results/discrepancies.md`.

## Claims supported
C05
