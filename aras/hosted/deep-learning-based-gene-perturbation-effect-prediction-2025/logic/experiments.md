# Experiments

All runs were launched by `benchmark/submission/run_perturbation_benchmark.R` and analysed in the R Markdown notebooks under `notebooks/` (pointer index: `src/artifacts.md`; GitHub base `https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/`). Per-figure Source Data are indexed in `evidence/results/source_data_index.md`.

## E01: Double perturbation prediction error against no-change and additive baselines
- **Verifies**: C01, C08, C09
- **Evidence**: evidence/figures/figure1.md, evidence/figures/extended_data_figure1.md, evidence/results/source_data_index.md
- **Run**: `benchmark/submission/run_perturbation_benchmark.R` (`make_double_perturbation_jobs`, lines 56–89; launched for seeds 1:5 at line 92) calling the runners `run_scgpt.py`, `run_gears.py`, `run_geneformer.py`, `run_uce.py`, `run_scbert.py`, `run_cpa.py`, `run_additive_model.py`, `run_ground_truth_for_combinatorial_perturbations.py`, `run_scfoundation.py`; split by `prepare_perturbation_data.py` (lines 100–115); analysis `notebooks/double_perturbation_analysis.Rmd` (see `src/artifacts.md`)
- **Setup**:
  - Model: scGPT, scFoundation, UCE* (4-layer), scBERT*, Geneformer*, GEARS, CPA (asterisk = linear decoder on embeddings); baselines 'no change' and 'additive'
  - Hardware: shared cluster GPUs (RTX 3090, A40, L40s, H100; see E09); baselines CPU only
  - Dataset: Norman et al. K562 CRISPRa (100 single + 124 double perturbations, 19,264 genes) as reprocessed by scFoundation
  - System: R 4.4.1 / Python 3.10 environments per model (`src/environment.md`)
- **Procedure**:
  1. Assign all single perturbations and a random half of the double perturbations to training; the remaining double perturbations are split by the code into 'test' and 'val' halves, both of which are evaluated.
  2. Fine-tune each model on the training conditions (default/tutorial parameters; scFoundation five epochs because of a 3-day cap) and predict the held-out doubles; compute the additive and no-change predictions.
  3. Compute the L2 distance and Pearson delta between predicted and observed pseudobulk expression on the 1,000 genes most highly expressed in control.
  4. Repeat the whole procedure, including the random split, five times.
- **Metrics**: L2 distance (log-expression units) per held-out perturbation; mean per model; Pearson delta (unitless).
- **Expected outcome**:
  - The additive baseline has lower mean L2 than every deep learning model.
  - CPA is worse than the no-change baseline.
- **Baselines**: no change; additive
- **Dependencies**: none

## E02: Alternative error measures and read-out gene sets for both benchmarks
- **Verifies**: C01, C04, C07
- **Evidence**: evidence/figures/extended_data_figure2.md, evidence/figures/extended_data_figure8.md
- **Run**: `notebooks/double_perturbation_analysis.Rmd` and `notebooks/single_perturbation_analysis.Rmd` (gene-rank stratification; Pearson delta) on the predictions of E01 and E06
- **Setup**:
  - Model: as in E01 (double) and E06 (single)
  - Hardware: n/a (analysis of stored predictions)
  - Dataset: Norman (double); Replogle K562, Replogle RPE1, Adamson (single)
  - System: R notebooks
- **Procedure**:
  1. Compute Pearson delta per held-out perturbation and model.
  2. Recompute mean L2 for the top n genes for a grid of n, with genes ranked by control expression or by observed differential expression.
- **Metrics**: Pearson delta; mean L2 as a function of n.
- **Expected outcome**:
  - The model ranking against the baselines is the same as with L2 on 1,000 genes.
- **Baselines**: no change, additive (double); mean, LM based on training (single)
- **Dependencies**: E01, E06

## E03: Identifying observed genetic interactions with an empirical null
- **Verifies**: C02
- **Evidence**: evidence/figures/extended_data_figure3.md, evidence/figures/figure1.md
- **Run**: `notebooks/double_perturbation_analysis.Rmd` lines 395–431 (differences from additivity; `locfdr::locfdr(..., nulltype = 1)` with `set.seed(1)`; thresholds at local fdr closest to 0.05)
- **Setup**:
  - Model: none (ground truth)
  - Hardware: n/a
  - Dataset: Norman, all 124 double perturbations × 1,000 most highly expressed genes (split 1 ground truth)
  - System: R, `locfdr` 1.1-8
- **Procedure**:
  1. For each double perturbation and read-out gene, compute observed expression minus additive expectation.
  2. Fit Efron's empirical null to the distribution of these differences.
  3. Call interactions beyond the lower/upper thresholds at 5% FDR; classify them as buffering, synergistic, opposite or other.
- **Metrics**: number and fraction of interactions per class.
- **Expected outcome**:
  - Most values are additive; among interactions buffering is more frequent than synergy; opposite interactions are absent or rare.
- **Baselines**: n/a
- **Dependencies**: none

## E04: Predicting genetic interactions from each model's deviation from additivity
- **Verifies**: C02, C07
- **Evidence**: evidence/figures/figure1.md, evidence/figures/extended_data_figure4.md
- **Run**: `notebooks/double_perturbation_analysis.Rmd` (TPR/FDP with running maximum at line 732; top-500 selection at line 783; PR/ROC curves) on the predictions of E01 and the interaction calls of E03
- **Setup**:
  - Model: all models of E01 plus no change
  - Hardware: n/a
  - Dataset: 1,000 read-out genes × 62 held-out double perturbations × 5 splits per model
  - System: R notebooks
- **Procedure**:
  1. Rank each model's predictions by absolute difference from the additive expectation.
  2. For every threshold, compute TPR and FDP against the observed interactions of E03; average curves across splits.
  3. Compute PR and ROC curves and AUC per split.
  4. Classify the 500 largest predicted deviations per model by predicted class and compare with the observed class.
- **Metrics**: TPR vs FDP; PRC and ROC AUC (mean ± s.e. across splits); class composition.
- **Expected outcome**:
  - No model's curve lies above the no-change curve; predicted synergies are rare. The paper expects mostly buffering predictions; the Fig. 1f counts show this for scGPT, UCE*, scBERT* and GEARS, while scFoundation, Geneformer* and CPA predict opposite more often (D18).
- **Baselines**: no change (additive has no curve)
- **Dependencies**: E01, E03

## E05: Recurrence of genes and perturbations among top predictions, and prediction variance
- **Verifies**: C03
- **Evidence**: evidence/figures/extended_data_figure5.md, evidence/figures/extended_data_figure6.md, evidence/figures/extended_data_figure7.md
- **Run**: `notebooks/double_perturbation_analysis.Rmd` (top-100 recurrence at lines 1210–1226; HBG2/HBZ panels at lines 1303–1347) and `notebooks/dataset_overview.Rmd` (variance histograms of Extended Data Fig. 7 with a pseudo-log axis, lines 281 and 366)
- **Setup**:
  - Model: all models of E01; for Extended Data Fig. 7b the single-perturbation models of E06
  - Hardware: n/a
  - Dataset: Norman (a); Replogle K562 (Extended Data Fig. 7b)
  - System: R notebooks
- **Procedure**:
  1. Per split, take each model's 100 predictions that differ most from additivity and count genes and perturbations.
  2. For HBG2 and HBZ, plot predicted vs observed expression per test perturbation (split 1).
  3. Compute per-gene standard deviation of predictions across perturbations and compare with the ground truth.
- **Metrics**: counts among top 100; predicted vs observed expression; per-gene SD.
- **Expected outcome**:
  - A few genes dominate the top predictions of low-variance models; several models' predictions barely vary across perturbations.
- **Baselines**: ground truth; no change
- **Dependencies**: E01, E04

## E06: Single unseen perturbation prediction against mean and linear baselines
- **Verifies**: C04, C07, C09
- **Evidence**: evidence/figures/figure2.md, evidence/figures/extended_data_figure8.md, evidence/figures/extended_data_figure7.md
- **Run**: `benchmark/submission/run_perturbation_benchmark.R` (`make_single_perturbation_jobs`, lines 8–54; launched for seeds 1:2 at line 100) calling `run_scgpt.py`, `run_gears.py`, `run_geneformer.py`, `run_uce.py`, `run_scbert.py`, `run_mean_prediction.R`, `run_linear_pretrained_model.R`; split by `prepare_perturbation_data.py` (GEARS 'simulation', lines 116–120); analysis `notebooks/single_perturbation_analysis.Rmd`
- **Setup**:
  - Model: scGPT, UCE*, scBERT*, Geneformer*, GEARS (scFoundation and CPA excluded)
  - Hardware: cluster GPUs (Source Data of Extended Data Fig. 10 also contain these runs)
  - Dataset: Replogle K562 and RPE1 (5,000 genes) and Adamson K562 (5,060 genes), CRISPRi, as provided by GEARS
  - System: as E01
- **Procedure**:
  1. Split perturbations with GEARS' 'simulation' procedure (two seeds).
  2. Train each model and predict the held-out single perturbations; compute the mean and LM (K = 10, λ = 0.1) baselines.
  3. Restrict to perturbations predicted by all models; compute L2 on the 1,000 most expressed genes and Pearson delta.
- **Metrics**: L2 per perturbation; mean per model and dataset; Pearson delta.
- **Expected outcome**:
  - No deep learning model consistently beats the mean or LM baseline across the three datasets.
- **Baselines**: mean; LM based on training (G and P from PCA of training data)
- **Dependencies**: none

## E07: Substituting pretrained embeddings into the linear model
- **Verifies**: C05
- **Evidence**: evidence/figures/figure2.md
- **Run**: `benchmark/src/run_linear_pretrained_model.R` with gene/pert embedding arguments set in `run_perturbation_benchmark.R` lines 32–39; embeddings from `extract_gene_embedding_scgpt.py`, `extract_gene_embedding_scfoundation.py`, `extract_pert_embedding_from_gears.R`, `extract_pert_embedding_pca.R`; forest plot `notebooks/single_perturbation_analysis.Rmd` lines 513–560
- **Setup**:
  - Model: LM with G from scGPT or scFoundation, random G, P from GEARS, random P, P from a reference Replogle screen (RPE1 for Replogle K562; Replogle K562 for Replogle RPE1 and for Adamson, which is itself a K562 dataset)
  - Hardware: n/a for the LM fits (GPU only for embedding extraction where needed)
  - Dataset: as E06
  - System: R 4.4.1
- **Procedure**:
  1. Extract G from scGPT (encoder over the vocabulary) and scFoundation (`pos_emb.weight`), P from GEARS' GO graph, and P from a 10-dimensional PCA of the reference screen's perturbation means.
  2. Replace the training-data estimate of G or P with the external matrix and refit W.
  3. Compute per-perturbation L2 ratio to the mean baseline; bootstrap the mean ratio (10,000 iterations) for a 95% interval.
- **Metrics**: mean L2 ratio relative to the mean baseline (lower is better), 95% bootstrap interval.
- **Expected outcome**:
  - Atlas-pretrained gene embeddings give a small improvement; the perturbation embedding from the reference Replogle screen (another cell line for the two Replogle datasets, the same cell line for Adamson) gives the largest and most consistent improvement.
- **Baselines**: mean; LM with G and P from training; random G / random P
- **Dependencies**: E06

## E08: Dependence of cell-line transfer on differential expression between K562 and RPE1
- **Verifies**: C05, C06
- **Evidence**: evidence/figures/extended_data_figure9.md
- **Run**: `notebooks/single_perturbation_analysis.Rmd` lines 600–720 (baseline comparison, `lm` fits of error and Pearson delta on absolute expression difference) on the `lpm_k562PertEmb` / `lpm_rpe1PertEmb` predictions of E07
- **Setup**:
  - Model: LM with P from the other Replogle cell line
  - Hardware: n/a
  - Dataset: Replogle K562 and RPE1
  - System: R notebooks
- **Procedure**:
  1. Compare control expression of shared genes between the two lines.
  2. Regress per-gene absolute error on the gene's absolute expression difference between lines.
  3. Regress per-perturbation Pearson delta on the target gene's absolute expression difference.
- **Metrics**: Pearson correlation; slopes of linear fits.
- **Expected outcome**:
  - Error increases and Pearson delta decreases with cross-line expression difference.
- **Baselines**: n/a
- **Dependencies**: E07

## E09: Computational resource use on the double perturbation task
- **Verifies**: C08
- **Evidence**: evidence/figures/extended_data_figure10.md
- **Run**: GNU time records of the E01 cluster jobs (`benchmark/submission/wrap_scripts.R` sets per-method GPU requests); written to `output/single_perturbation_jobs_stats.tsv` by `benchmark/submission/run_perturbation_benchmark.R` (line 139), plotted in `notebooks/double_perturbation_analysis.Rmd` lines 1388–1430; values in Source Data `MOESM12`
- **Setup**:
  - Model: all E01 models
  - Hardware: RTX 3090, A40, L40s, H100 (as logged per job)
  - Dataset: Norman
  - System: cluster jobs measured with GNU time
- **Procedure**:
  1. Record elapsed time and peak memory for each model and split.
  2. Plot per model, coloured by GPU.
- **Metrics**: elapsed time (log scale), peak memory (GB).
- **Expected outcome**:
  - Foundation models need hours to days of GPU time; the additive baseline needs minutes without a GPU.
- **Baselines**: additive
- **Dependencies**: E01
