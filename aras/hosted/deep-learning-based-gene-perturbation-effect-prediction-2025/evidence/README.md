# Evidence Index

Ledger: the paper has 2 numbered main figures (Fig. 1–2), 10 Extended Data figures (Extended Data Fig. 1–10) and **no numbered tables**. All 12 figures are filed below, each with a markdown file and a `.png` screenshot rendered from the version-of-record PDF with PyMuPDF at 200 dpi. The only tabular figure content, the dataset table in Extended Data Fig. 1a (the Source Data calls it "Extended Data Fig./Table 1"), is transcribed in `figures/extended_data_figure1.md`. There are no Supplementary figures or tables beyond the items listed under "Supplementary files".

Numbers in the figure files come from printed labels or, where marked "computed by ARA from Source Data", from the publisher's Source Data workbooks; Extended Data Fig. 7 (no Source Data, no labels) is read approximately and marked ≈.

## Tables
| File | Source | Claims | Description |
|------|--------|--------|-------------|
| — | — | — | The paper has no numbered tables. Extended Data Fig. 1a (dataset overview table) is filed with Extended Data Fig. 1. |

## Figures
| File | Source | Claims | Description |
|------|--------|--------|-------------|
| [figures/figure1.md](figures/figure1.md) | Fig. 1, p. 1658 | C01, C02, C09 | Double perturbation prediction: L2 error beeswarm, example scatter, TPR vs FDP of interaction calls, interaction-class schematic, observed class composition, mosaic of top-500 predicted deviations |
| [figures/figure2.md](figures/figure2.md) | Fig. 2, p. 1659 | C04, C05, C09 | Single unseen perturbation prediction: L2 beeswarm on three datasets, linear-model schematic, forest plot of error relative to the mean baseline incl. pretrained embeddings |
| [figures/extended_data_figure1.md](figures/extended_data_figure1.md) | Extended Data Fig. 1 | C01, C04 | Dataset overview table, perturbation UMAPs, target-gene expression change |
| [figures/extended_data_figure2.md](figures/extended_data_figure2.md) | Extended Data Fig. 2 | C01, C07 | Pearson delta and L2 vs number of read-out genes (double perturbations) |
| [figures/extended_data_figure3.md](figures/extended_data_figure3.md) | Extended Data Fig. 3 | C02 | QQ plot and empirical-null decomposition of deviations from additivity; interaction counts |
| [figures/extended_data_figure4.md](figures/extended_data_figure4.md) | Extended Data Fig. 4 | C02, C07 | Precision-recall and ROC curves for interaction detection with AUC ± s.e. |
| [figures/extended_data_figure5.md](figures/extended_data_figure5.md) | Extended Data Fig. 5 | C03 | Recurring genes and perturbations among the top 100 predicted deviations per split |
| [figures/extended_data_figure6.md](figures/extended_data_figure6.md) | Extended Data Fig. 6 | C03 | Predicted vs observed HBG2 and HBZ expression per test perturbation (split 1) |
| [figures/extended_data_figure7.md](figures/extended_data_figure7.md) | Extended Data Fig. 7 | C03 | Histograms of per-gene SD of predictions across perturbations (Norman, Replogle K562) |
| [figures/extended_data_figure8.md](figures/extended_data_figure8.md) | Extended Data Fig. 8 | C04, C07 | Pearson delta and L2 vs number of read-out genes (single perturbations) |
| [figures/extended_data_figure9.md](figures/extended_data_figure9.md) | Extended Data Fig. 9 | C06 | K562 vs RPE1 expression; transfer error and Pearson delta vs differential expression |
| [figures/extended_data_figure10.md](figures/extended_data_figure10.md) | Extended Data Fig. 10 | C08 | Elapsed time and peak memory per model and split, coloured by GPU |

## Run records
| File | Source | Claims | Description |
|------|--------|--------|-------------|
| [results/source_data_index.md](results/source_data_index.md) | Source Data MOESM3–MOESM12; repository `source_data/`, `plots/` | C01–C09 | Index of the per-figure Source Data workbooks, the repository copies and rendered figure PDFs |

## Supplementary files (not numbered figures or tables)
| Item | What it is | How it is used in this ARA |
|------|------------|----------------------------|
| MOESM1 Reporting Summary (PDF, image-only, 3 pages) | Nature Portfolio reporting summary: software versions (R 4.4.1, Python 3.10.4, igraph 2.1.4, locfdr 1.1-8), data and code availability, "We did not exclude any data", blinding statement | `src/environment.md`; constraints D10, D11 |
| MOESM2 Transparent Peer Review file (PDF) | Editor letters, two reviewers' reports and the authors' point-by-point response | Decisions and experiments in `trace/exploration_tree.yaml` (N03, N04, N05, N06, N15, N16, N17, N21, N24, N25, N26, N27) |
| MOESM3–MOESM12 Source Data (xlsx) | Data behind Figs. 1–2 and Extended Data Figs. 1–3, 5, 6, 8–10 | Values in the figure files; index in `results/source_data_index.md` |
| `41592_2025_2772_Fig3_ESM.jpg` … `Fig12_ESM.jpg` | Publisher images of Extended Data Figs. 1–10 | Cross-check of the PDF screenshots (same content) |
