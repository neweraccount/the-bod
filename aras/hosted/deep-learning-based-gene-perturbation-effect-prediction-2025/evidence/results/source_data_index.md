# Source Data and run-output index
- **Trace node**: N12, N13, N14, N15, N16, N22, N24, N25, N26 (see `trace/exploration_tree.yaml`)
- **Claim**: C01–C09

The per-run predictions are not in the repository (the paper says the Zenodo archive, ref 33, "also contains the results of the intermediate calculations needed to reproduce all figures"). What is available are the publisher's Source Data workbooks (one per figure) and, in the repository, the same set of workbooks and the rendered figure PDFs. The tables below point to them; numbers derived from them are in the figure files under `evidence/figures/`.

## Publisher Source Data (Nature Methods supplementary files)

| File | XML caption | Sheets | Figure | Rows / content |
|---|---|---|---|---|
| `41592_2025_2772_MOESM3_ESM.xlsx` | Source Data Fig. 1 | Panel A, Panel B, Panel C, Panel E, Panel F | Fig. 1 | Panel A: 2,790 rows (9 methods × 62 doubles × 5 splits; L2, Pearson delta). Panel C: 101 FDP grid points × 8 methods. Panel E: interaction class counts |
| `41592_2025_2772_MOESM4_ESM.xlsx` | Source Data Fig. 2 (caption text says "Fig. 1", constraints D13) | Panel A, Panel C | Fig. 2 | Panel A: L2 per perturbation, 7 methods × (262 K562 + 413 RPE1 + 48 Adamson) rows. Panel C: all methods incl. LM variants and CPA |
| `41592_2025_2772_MOESM5_ESM.xlsx` | Source Data Extended Data Fig./Table 1 | Panel B, Panel C | Extended Data Fig. 1 | UMAP coordinates; target-gene expression before/after |
| `41592_2025_2772_MOESM6_ESM.xlsx` | Source Data Extended Data Fig./Table 2 | Panel A, Panel B | Extended Data Fig. 2 | Pearson delta per perturbation; mean L2 vs rank (expression / DE) |
| `41592_2025_2772_MOESM7_ESM.xlsx` | Source Data Extended Data Fig./Table 3 | Sheet1 | Extended Data Fig. 3 | 124,000 rows: AB, A, B, ctrl and `error` per gene × double perturbation (split 1) |
| `41592_2025_2772_MOESM8_ESM.xlsx` | Source Data Extended Data Fig./Table 5 | Panel A, Panel B | Extended Data Fig. 5 | counts of genes / perturbations among the top 100 per split and method |
| `41592_2025_2772_MOESM9_ESM.xlsx` | Source Data Extended Data Fig./Table 6 | Sheet1 | Extended Data Fig. 6 | HBG2/HBZ predictions, observations and additive expectation, split 1 |
| `41592_2025_2772_MOESM10_ESM.xlsx` | Source Data Extended Data Fig./Table 8 | Panel A, Panel B | Extended Data Fig. 8 | Pearson delta per perturbation; mean L2 vs rank (expression-sorted only) |
| `41592_2025_2772_MOESM11_ESM.xlsx` | Source Data Extended Data Fig./Table 9 | Panel A, Panel C | Extended Data Fig. 9 | K562 vs RPE1 baseline expression (2,832 genes); Pearson delta per transfer prediction (no Panel B) |
| `41592_2025_2772_MOESM12_ESM.xlsx` | Source Data Extended Data Fig./Table 10 | Sheet1 | Extended Data Fig. 10 | GNU time metrics (elapsed, max memory) and GPU per job; includes the single-perturbation jobs (34 per dataset), which are not plotted |

No Source Data are provided for Extended Data Figs. 4 and 7 (Data availability: «Source data for Figs. 1 and 2 and Extended Data Figs. 1–3, 5, 6 and 8–10 are provided.»).

## Repository copies (commit `bfa6eeea2bd145a1af2ec0127a2e808cc38456a9`)

Base URL: `https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/`

| Repository file | Same sheet layout as | Rendered figure in `plots/` |
|---|---|---|
| `source_data/perturbation_prediction.xlsx` | MOESM3 (Fig. 1) | `plots/perturbation_prediction.pdf` |
| `source_data/single_perturbation_prediction.xlsx` | MOESM4 (Fig. 2) | `plots/single_perturbation_prediction.pdf` |
| `source_data/suppl-dataset_overview.xlsx` | MOESM5 (ED Fig. 1) | `plots/suppl-dataset_overview.pdf` |
| `source_data/suppl-pearson_delta_performance.xlsx` | MOESM6 (ED Fig. 2) | `plots/suppl-pearson_delta_performance.pdf` |
| `source_data/suppl-qqplot.xlsx` | MOESM7 (ED Fig. 3) | `plots/suppl-qqplot.pdf` |
| — | (ED Fig. 4) | `plots/suppl-roc_curves.pdf` |
| `source_data/suppl-non_additive_gene_reoccurence.xlsx` | MOESM8 (ED Fig. 5) | `plots/suppl-non_additive_gene_reoccurence.pdf` |
| `source_data/suppl-top_gene_plots.xlsx` | MOESM9 (ED Fig. 6) | `plots/suppl-top_gene_plots.pdf` |
| — | (ED Fig. 7) | `plots/suppl-prediction_variation.pdf` |
| `source_data/suppl-pearson_delta_performance_single_pert.xlsx` | MOESM10 (ED Fig. 8) | `plots/suppl-pearson_delta_performance_single_pert.pdf` |
| `source_data/suppl-k562_rpe1_transfer.xlsx` | MOESM11 (ED Fig. 9) | `plots/suppl-k562_rpe1_transfer.pdf` |
| `source_data/suppl-resource_usage.xlsx` | MOESM12 (ED Fig. 10) | `plots/suppl-resource_usage.pdf` |
| — | not in the paper | `plots/response-deep_learning_specific_calls.pdf` (file name prefix "response-"; not part of the published figures) |

The repository workbooks have the same sheet names as the publisher files but are not byte-identical; this ARA computed all values from the publisher files.

## Other run outputs and figure assets in the repository
- Rendered notebooks: `notebooks/dataset_overview.html`, `notebooks/double_perturbation_analysis.html`, `notebooks/single_perturbation_analysis.html`.
- Illustration sources: `illustrations/model_comparison.ai`, `illustrations/model_comparisonArtboard 1.pdf`, a high-resolution PNG export of the same artboard in `illustrations/` (figure artwork; which panel they belong to is not stated).
- Job resource statistics are written to `output/single_perturbation_jobs_stats.tsv` by `benchmark/submission/run_perturbation_benchmark.R:139`; that file is not in the repository (its content is in MOESM12).
