# Supplementary Figure 3: Twin-leakage vs gold-standard performance coloured by phenotype similarity

- **Source**: Supplementary Figure 3, Supplementary Information section S3 (MOESM1 p. 4)
- **Caption**: "Supplementary Figure 3. Comparison of prediction performance with twin leakage (y-axis) and the gold standard (x-axis) colored by phenotype similarity, related to Figure 6. An MAE Ratio closer to zero entails greater similarity between twins. The shape of each point indicates the phenotype. AP: Attention CBCL Syndrome Scale Raw Score; MR: WISC-V Matrix Reasoning Total Raw Score; Anx/Dep: Anxiety and Depression CBCL Syndrome Scale Raw Score; Aggression: Aggressive CBCL Syndrome Scale Raw Score; Internal: Internal CBCL Syndrome Scale Raw Score; External: External CBCL Syndrome Scale Raw Score."
- **Screenshot**: supp_figure3.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels for layout; point coordinates are the Supp. Fig. 2 medians (Source Data sheet `figure_s2`) and colours are the MAE ratios from `data/pheno_similarity.csv`, both recomputed, not read from pixels
- **Reading confidence**: high
- **Plot kind**: scatter, 4 panels (Ridge, SVR, CPM, Random Forest), dashed identity line
- **Axes**: X = r_no leakage (unitless, scale: linear, −0.05 to 0.25); Y = r_twin leakage (unitless, scale: linear, −0.05 to 0.25); colour = MAE ratio (legend 0.15–0.75)

## MAE ratio per phenotype (`data/pheno_similarity.csv`; ratio = all_twin_mae / all_other_mae as in `make_plots.ipynb`; ARA-computed)
| Phenotype | twin MAE | non-twin MAE | MAE ratio |
|---|---|---|---|
| Age | 0.009 | 0.677 | 0.013 |
| External | 2.870 | 4.623 | 0.621 |
| Aggression | 2.279 | 3.525 | 0.646 |
| Internal | 3.297 | 4.948 | 0.666 |
| Anx/Dep | 2.016 | 2.731 | 0.738 |
| AP | 2.121 | 2.846 | 0.745 |
| MR | 3.112 | 3.926 | 0.793 |

The csv holds 7 aggregate rows (one per phenotype); no participant-level values.

## Trend summary
All points lie on or above the identity line. *ARA reading of the Supp. Fig. 2 medians*: age (MAE ratio ≈0.01, by far the most similar phenotype between twins) has the largest gap in each of the four models, but for ridge and SVR the CBCL scales (ratios ≈0.62–0.74) come close (ridge: age 0.044 vs 0.036–0.041), and AP and MR, with ratios similar to the CBCL scales, have smaller gaps (ridge 0.021 and 0.015). So similarity alone does not order the gaps. The SI concludes «The most similar phenotypes did not necessarily show greater leakage effects (Figure S3)» (MOESM1 p. 4).

## Claims supported
C05
