# Evidence Index

Evidence ledger for Rosenblatt et al. (2024), "Data leakage inflates prediction performance in connectome-based machine learning models".

**Numbered objects in the source**: 10 main-text figures (Figs. 1–10), 0 main-text tables, 1 Supplementary Table (Supplementary Table 1) and 14 Supplementary Figures (Supplementary Figs. 1–14). The paper has no Extended Data. **All 25 are filed**, each as a markdown file plus a `.png` screenshot. Main-figure screenshots are PyMuPDF renders of `paper.pdf` at 200 dpi; supplementary screenshots are PyMuPDF renders of the Supplementary Information PDF (`41467_2024_46150_MOESM1_ESM.pdf`) at 200 dpi, cropped to the figure and its caption. No object was left out.

Values in the markdown files are of two kinds, always labelled: values printed in the figure (e.g. r_med labels), and values recomputed by the ARA from the paper's Source Data workbook (per-seed performance values; no participant-level data). Visual readings are marked ≈.

## Tables
| File | Source | Claims | Description |
|------|--------|--------|-------------|
| [tables/supp_table1.md](tables/supp_table1.md) | Supplementary Table 1, SI §S1 (MOESM1 p. 1) | C01, C02, C03, C04, C05 | The five leakage types, why each is leakage, and their mapping to the Kapoor & Narayanan leakage taxonomy (verbatim, all 5 rows) |

## Figures
| File | Source | Claims | Description |
|------|--------|--------|-------------|
| [figures/figure1.md](figures/figure1.md) | Figure 1, Results (p. 2) | C01, C02, C03, C04, C05 | Diagram of the gold-standard pipeline and where each leakage form enters |
| [figures/figure2.md](figures/figure2.md) | Figure 2, Results "Performance of non-leaky pipelines" (p. 2) | C11 | HCPD r for the four non-leaky pipelines (gold standard, no covariate regression, no site correction, neither) |
| [figures/figure3.md](figures/figure3.md) | Figure 3, Results "Feature leakage" (p. 3) | C01, C06 | HCPD r, leaky feature selection vs gold standard |
| [figures/figure4.md](figures/figure4.md) | Figure 4, Results "Covariate-related leakage" (p. 3) | C03, C04 | HCPD r, leaky site correction and leaky covariate regression |
| [figures/figure5.md](figures/figure5.md) | Figure 5, Results "Subject-level leakage" (p. 4) | C02, C05, C06 | HCPD r, family leakage and 5/10/20% subject leakage |
| [figures/figure6.md](figures/figure6.md) | Figure 6, Results "Additional family leakage analyses in ABCD" (p. 4) | C05 | ABCD twin subset, gold standard vs twin leakage |
| [figures/figure7.md](figures/figure7.md) | Figure 7, Results "Evaluation of performance in additional datasets" (p. 5) | C01, C02, C03, C04, C05 | Δr and Δq² of every pipeline vs gold standard, pooled over 4 datasets × 3 phenotypes |
| [figures/figure8.md](figures/figure8.md) | Figure 8, Results "Comparing coefficients…" (p. 6) | C08, C11 | Correlation of ridge coefficients with the gold standard (r_coef) |
| [figures/figure9.md](figures/figure9.md) | Figure 9, Results "Effect of sample size" (p. 7) | C07, C09 | Δr at N = 100/200/300/400 for single 5-fold runs |
| [figures/figure10.md](figures/figure10.md) | Figure 10, Results "Sensitivity analyses" (p. 8) | C10 | HCPD structural connectomes (DTI), r for all pipelines |
| [figures/supp_figure1.md](figures/supp_figure1.md) | Supplementary Figure 1, SI §S2 (MOESM1 p. 2) | C01, C02, C03, C04, C11 | HCPD q² for all pipelines |
| [figures/supp_figure2.md](figures/supp_figure2.md) | Supplementary Figure 2, SI §S3 (MOESM1 p. 3) | C05 | ABCD twin subset, 4 models × 7 phenotypes, gold vs twin leakage |
| [figures/supp_figure3.md](figures/supp_figure3.md) | Supplementary Figure 3, SI §S3 (MOESM1 p. 4) | C05 | Twin-leakage vs gold r coloured by twin phenotype similarity (MAE ratio) |
| [figures/supp_figure4.md](figures/supp_figure4.md) | Supplementary Figure 4, SI §S3 (MOESM1 p. 5) | C05 | Family-percentage simulation in ABCD |
| [figures/supp_figure5.md](figures/supp_figure5.md) | Supplementary Figure 5, SI §S4 (MOESM1 p. 6) | C01, C02, C03, C04, C06, C09, C11 | ABCD, HBN, PNC r for all pipelines (ridge) |
| [figures/supp_figure6.md](figures/supp_figure6.md) | Supplementary Figure 6, SI §S4 (MOESM1 p. 7) | C01, C02, C03, C04, C11 | ABCD, HBN, PNC q² for all pipelines (ridge) |
| [figures/supp_figure7.md](figures/supp_figure7.md) | Supplementary Figure 7, SI §S4 (MOESM1 p. 8) | C08 | Pairwise coefficient correlations between all 11 pipelines |
| [figures/supp_figure8.md](figures/supp_figure8.md) | Supplementary Figure 8, SI §S4 (MOESM1 p. 9) | C08 | Subnetwork-level rank correlation of selected features vs gold standard |
| [figures/supp_figure9.md](figures/supp_figure9.md) | Supplementary Figure 9, SI §S4 (MOESM1 p. 10) | C07 | Δr of medians over 10 CV seeds at N = 100–400 |
| [figures/supp_figure10.md](figures/supp_figure10.md) | Supplementary Figure 10, SI §S4 (MOESM1 p. 11) | C10 | SVR, r, 4 datasets |
| [figures/supp_figure11.md](figures/supp_figure11.md) | Supplementary Figure 11, SI §S4 (MOESM1 p. 12) | C10 | CPM, r, 4 datasets |
| [figures/supp_figure12.md](figures/supp_figure12.md) | Supplementary Figure 12, SI §S4 (MOESM1 p. 13) | C10 | SVR, q², 4 datasets |
| [figures/supp_figure13.md](figures/supp_figure13.md) | Supplementary Figure 13, SI §S4 (MOESM1 p. 14) | C10 | CPM, q², 4 datasets |
| [figures/supp_figure14.md](figures/supp_figure14.md) | Supplementary Figure 14, SI (MOESM1 p. 15) | C10 | HCPD structural connectomes (DTI), q² |

## Results (ARA-authored derived records)
| File | Source | Claims | Description |
|------|--------|--------|-------------|
| [results/source_data_check.py](results/source_data_check.py) | Source Data workbook (MOESM4 = repo `data/source_data.xlsx`) and `data/pheno_similarity.csv` at the pinned commit | all | Script that recomputes every Source-Data number quoted in this ARA (medians over seeds, deltas, ranges, quartiles). Run: `python source_data_check.py <source_data.xlsx> <pheno_similarity.csv>` (needs pandas, openpyxl) |
| [results/source_data_check.md](results/source_data_check.md) | Output of the script above | all | Tables of medians, deltas and ranges per figure sheet, plus the falsification checks for C05, C06, C07 and C11 (final sections); aggregate values only |
| [results/discrepancies.md](results/discrepancies.md) | Paper, SI, Peer Review File, Source Data, code | C01, C02, C05, C07, C08, C09, C12 | D01–D25: where the paper disagrees with itself, its Source Data or its code, and where the code disagrees with its own documentation |

## Not filed as separate objects
- **Peer Review File** (MOESM2) and **Reporting Summary** (MOESM3): no numbered tables or figures. Used for the exploration tree (`../trace/exploration_tree.yaml`) and for D14.
- **Source Data workbook** (MOESM4): not copied (14.9 MB of per-seed values); it is summarised by `results/source_data_check.md` and linked from `../src/artifacts.md`.
- **Publisher figure images** (`*_Fig<N>_HTML.jpg`, 683 px wide): not used; the PDF renders are sharper.
