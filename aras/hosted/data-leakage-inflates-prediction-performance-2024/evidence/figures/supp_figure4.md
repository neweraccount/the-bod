# Supplementary Figure 4: Simulation varying the percentage of participants with family members in ABCD

- **Source**: Supplementary Figure 4, Supplementary Information section S3 (MOESM1 p. 5)
- **Caption**: "Supplementary Figure 4. Simulation varying the percentage of participants with family members in the ABCD datasets, related to Figure 6. Ridge regression was performed for 100 random iterations with the datasets subsample consisting of 30, 40, 50, 60, 70, 80, 90, and 100% multi-participant families (100% is restricted to only participants with other family members). The error bars reflect the 2.5th and 97.5th percentiles of the 100 random iterations. AP: Attention Problems, MR: Matrix Reasoning."
- **Screenshot**: supp_figure4.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels for layout; values below are recomputed from the paper's Source Data (sheet `figure_s4`), not read from pixels
- **Reading confidence**: high
- **Plot kind**: line with shaded 2.5–97.5 percentile bands; solid = family leakage, dashed = no leakage
- **Axes**: X = "% participants with family members" (plotted as a fraction 0.3–1.0, scale: linear); Y = Pearson's r (unitless, scale: linear, 0–0.25)

## Median r, 100 seeds per point (Source Data sheet `figure_s4`; ARA-computed; Δ = family leakage − no leakage)
| Fraction with family members | Age no leak | Age leak | Age Δ | AP no leak | AP leak | AP Δ | MR no leak | MR leak | MR Δ |
|---|---|---|---|---|---|---|---|---|---|
| 0.3 | 0.245 | 0.246 | 0.001 | 0.128 | 0.128 | -0.000 | 0.242 | 0.242 | -0.000 |
| 0.4 | 0.210 | 0.214 | 0.004 | 0.130 | 0.130 | -0.000 | 0.223 | 0.224 | 0.001 |
| 0.5 | 0.203 | 0.207 | 0.004 | 0.125 | 0.126 | 0.001 | 0.203 | 0.205 | 0.002 |
| 0.6 | 0.199 | 0.204 | 0.005 | 0.109 | 0.111 | 0.001 | 0.181 | 0.185 | 0.003 |
| 0.7 | 0.188 | 0.193 | 0.005 | 0.090 | 0.098 | 0.008 | 0.176 | 0.178 | 0.003 |
| 0.8 | 0.196 | 0.199 | 0.003 | 0.064 | 0.073 | 0.008 | 0.178 | 0.185 | 0.008 |
| 0.9 | 0.214 | 0.218 | 0.005 | 0.036 | 0.048 | 0.012 | 0.175 | 0.182 | 0.007 |
| 1.0 | 0.222 | 0.229 | 0.007 | 0.051 | 0.057 | 0.007 | 0.183 | 0.186 | 0.003 |

Percentile bands (2.5th / 97.5th) are in `../results/source_data_check.md`, section "Supp. Fig. 4".

## Trend summary
The gap between the solid and dashed lines is ≈0 at 30% and grows to ≈0.005–0.012 at the higher fractions, but not monotonically (e.g. AP peaks at 90%, MR at 80%). The SI text: «In general, the effects of leakage increased as the fraction of participants coming from families with multiple members increased (Figure S4). However, the effects were still relatively small.» (MOESM1 p. 4). The no-leakage baseline itself falls as the fraction rises (fewer participants in the subsample).

## Note on sampling
The SI says single-member participants were «added in random fractions», but the code always takes the same first participants (see `../results/discrepancies.md`, D12).

## Claims supported
C05
