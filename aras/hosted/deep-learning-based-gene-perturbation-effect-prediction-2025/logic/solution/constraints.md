# Constraints, assumptions and limitations

## Boundary conditions
- Four datasets only: one double-perturbation dataset (Norman, K562, CRISPRa) and three single-perturbation datasets (Replogle K562, Replogle RPE1, Adamson K562; CRISPRi). Main text: «One limitation of our benchmark is that we used only four datasets.» They were chosen because the GEARS, scGPT and scFoundation publications used them.
- All datasets are cancer cell lines, which Geneformer's authors excluded from pretraining.
- The phenotype is the per-perturbation mean (pseudobulk) of log-normalised expression; single-cell distributions are not evaluated.
- Errors are computed on the 1,000 genes most highly expressed in the control condition (other gene sets in Extended Data Figs. 2b and 8b).
- Five random splits (double) and two GEARS 'simulation' splits (single).
- scFoundation is evaluated only on the double-perturbation task; CPA only on the double-perturbation task.

## Assumptions
- Default parameters and tutorial code approximate each model's intended use; the original authors were invited to review the code (H04).
- Additivity of log fold changes is the null for genetic interactions; deviations follow a Normal empirical null (`locfdr`).
- The training mean and a K = 10 linear model are sensible minimal baselines.

## Known limitations stated in the paper
- No attempt to improve the original quality control, e.g. excluding perturbations that did not reduce/increase their own target gene (Main text: «We also did not attempt to improve the original quality control, for example, by excluding perturbations that did not affect the expression of their own target gene and, thus, might not have worked as intended.»).
- UCE and scBERT inputs use ground-truth values of the perturbed genes, which may leak test information in their favour (H03).
- The simple baselines "are incapable of representing realistic biological complexity" (Main text p. 1660); the conclusion is that the models do not yet beat them, not that the baselines are good models of biology.
- The analysts were not blinded (Reporting Summary, MOESM1 p. 2).

## Paper–code and internal discrepancies found during compilation
Each item states what the paper says, what the code or Source Data show, and where. None of them was resolved by choosing one source; they are reported for the reader.

- **D1 — Extended Data Fig. 10 dataset size.** Caption: "19 624 genes and 81 143 cells". Main text: "19,264 genes"; Extended Data Fig. 1a: "19 264 × 84 143"; the code loads `gse133344_k562gi_oe_pert227_84986_19264_withtotalcount.h5ad` (`benchmark/src/prepare_perturbation_data.py:59`).
- **D2 — Fig. 2 counts.** Captions of Fig. 2a and 2c: "134, 210 and 24" unseen perturbations across two splits. Source Data Fig. 2a: 262 / 413 / 48 rows per model (134+128, 210+203, 24+24 for the two splits); Fig. 2c Source Data after the notebook's filtering: 214 / 224 / 20 rows. Methods give 73 / 398 / 629 valid perturbations (Adamson / K562 / RPE1), which match neither sheet's unique perturbations (40 / 216 / 353 in Fig. 2a). Recorded in `evidence/figures/figure2.md`.
- **D3 — Fig. 2c opacity rule.** Caption: opacity reduced "if the confidence interval contains 0"; code: `includes_zero = l2$conf.lower < 1 & l2$conf.higher > 1` (`notebooks/single_perturbation_analysis.Rmd:535`), i.e. contains 1 (the null for a ratio). The x axis uses `scales::log2_trans()` (line 550), not stated in the caption.
- **D4 — Extended Data Fig. 6 vs main text.** Main text: all models except Geneformer and scFoundation predicted LFC ≈ 0 for HBG2/HBZ. Source Data `MOESM9`: true for scGPT, UCE*, scBERT* (0.24–0.45), but GEARS and CPA predict near-constant LFCs of 0.81–1.48 (`evidence/figures/extended_data_figure6.md`).
- **D5 — Extended Data Fig. 7 splits.** Caption: "aggregated across five test-training splits"; panel b (Replogle K562) comes from the single-perturbation benchmark, which has two splits (`run_perturbation_benchmark.R:100`).
- **D6 — GEARS perturbation embedding.** Methods: "a spectral embedding31,32 of the pathway membership matrix", and all linear models use K = 10. Code: `igraph::embed_adjacency_matrix(gr, no = 2, which = "lm", scaled = TRUE)` on a weighted graph built from GEARS' GO similarity file (`go_essential_all.csv`, column `importance`) (`benchmark/src/extract_pert_embedding_from_gears.R:23-31`); the embedding has 2 dimensions, and the `pca_dim` argument passed by the job definition is not used in this script.
- **D7 — Extended Data Fig. 9 caption.** Panel b: "one of the 122 double perturbations from five test-training splits", although the panel analyses single-perturbation transfer between Replogle K562 and RPE1; 122 is the number of distinct double perturbations in the Fig. 1 Source Data. Panel c: "for the RPE1 dataset", but both transfer directions are shown.
- **D8 — CPA validation split.** `cpa.CPA(..., train_split='train', valid_split='test', test_split='ood', ...)` (`benchmark/src/run_cpa.py:127-133`) with `early_stopping_patience=5` (line 140): the 'test' half of the held-out doubles is CPA's validation set for early stopping, while both 'test' and 'val' halves are evaluated. Not mentioned in the paper. (This would, if anything, favour CPA.)
- **D9 — UCE input scales.** `run_uce.py` converts `adata.X` (log-normalised) back to counts (lines 68–73) but overwrites the perturbed genes with rows of `adata[...].X` (log-normalised values) (lines 88–91), so the overwritten entries are on a different scale from the rest of the count matrix. The paper describes the overwrite but not the scale.
- **D10 — Excluded conditions vs "We did not exclude any data".** `run_scfoundation.py:51-53` removes the conditions "IER5L+ctrl" and "LYL1+IER5L"; `run_scgpt.py:140-151` drops conditions whose genes are not in its gene list. The Reporting Summary states "We did not exclude any data."
- **D11 — Zenodo DOI.** Reference 33: 10.5281/zenodo.14832393; Reporting Summary (p. 2): https://doi.org/10.5281/zenodo.14833202.
- **D12 — scFoundation GPU.** `benchmark/README.md:11`: "We used an L40S."; Source Data `MOESM12`: A40 for all five scFoundation runs.
- **D13 — Source Data caption.** The XML caption of the Fig. 2 Source Data file (MOESM4) reads "The raw data used to make the plots in Fig. 1."; its sheets (Panel A, Panel C with datasets adamson / replogle_k562_essential / replogle_rpe1_essential) are Fig. 2 data.
- **D14 — Standard error of ground truth.** `run_ground_truth_for_combinatorial_perturbations.py:45` computes `std(axis=0) / n` (not `/ sqrt(n)`). Whether this quantity enters any reported figure is not determined here; the main metrics use the means.
- **D15 — L2 naming.** Methods define $L_2(\hat{y}, y) = \sqrt{\sum_g (\hat{y}_g - y_g)^2}$ "(also called root mean squared error)"; the formula has no division by the number of genes, i.e. it is the Euclidean distance, not a mean.
- **D16 — scFoundation epochs.** The runner's default is 15 epochs (`run_scfoundation.py:22`); the job sets 5 (`run_perturbation_benchmark.R:74`), consistent with the Methods ("five epochs").
- **D17 — Code link in Methods.** Methods link to `tree/main/benchmark/src`; this ARA pins commit `bfa6eeea2bd145a1af2ec0127a2e808cc38456a9` (tag "publication").
- **D18 — "All models mostly predicted buffering interactions" vs Fig. 1f.** Main text, pp. 1657, 1659: «All models mostly predicted buffering interactions.» The printed n labels of the Fig. 1f mosaics (`evidence/figures/figure1.md:84-94`), which ARA recomputed from Source Data `MOESM3` sheet "Panel F" with the notebook's classification rule (`notebooks/double_perturbation_analysis.Rmd:783-791`, label "anti" = opposite; identical counts except 501 rows for No change), give buffering / opposite counts among each model's 500 largest predicted deviations of 351 / 149 (scGPT), 333 / 167 (UCE*), 333 / 167 (scBERT*), 267 / 216 (GEARS) and 500 / 0 (No change), but 221 / 274 (scFoundation), 189 / 230 (Geneformer*) and 17 / 403 (CPA). For these three models opposite predictions outnumber buffering ones, so the sentence holds for four of the seven deep learning models. The ARA reports the paper's sentence in C02 but does not assert it.
