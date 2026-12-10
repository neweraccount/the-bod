# Codebase pointer index

Repository: `const-ae/linear_perturbation_prediction-Paper` at commit `bfa6eeea2bd145a1af2ec0127a2e808cc38456a9` (git tag "publication"); the paper's code entry point is `benchmark/src`. Every code and configuration file in the repository is listed below with a link at the pinned commit. Outputs committed to the repository (rendered notebook HTML, `plots/*.pdf`, `source_data/*.xlsx`, `illustrations/*`) are run records or figure assets and are indexed in `evidence/results/source_data_index.md`, not here. No code is transcribed into this ARA (`src/execution/` is absent) because the repository is public and versioned.

## Data preparation and splits
- **File(s) in repo**: [`benchmark/src/prepare_perturbation_data.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/prepare_perturbation_data.py)
- **Nature**: Python script
- **What it does / contains**: Downloads the Norman (scFoundation figshare file 44477939, line 52) and GEARS datasets, and writes the test/train/val condition sets: for `norman_from_scfoundation` all singles plus a random half of the doubles for training, the rest split into 'test' and 'val' (lines 100–115); otherwise GEARS' `prepare_split(split = 'simulation', seed = ...)` (lines 116–120).
- **How to use / run**: `python prepare_perturbation_data.py --dataset_name <name> --seed <n> ...` (submitted via `wrap_scripts.R::prepare_perturbation_data`)
- **Claims supported**: C01, C04

## scGPT runner
- **File(s) in repo**: [`benchmark/src/run_scgpt.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_scgpt.py)
- **Nature**: Python script
- **What it does / contains**: Fine-tunes scGPT for perturbation prediction following its tutorial (lr 1e-4, batch 64, line 111–112; epochs default 15, line 46; early_stop 5, line 116), filters conditions whose genes are not in its vocabulary (lines 140–151), keeps the model with the best validation loss, and writes predictions.
- **How to use / run**: Called by `wrap_scripts.R::scgpt_combinatorial_prediction` (single and double benchmarks)
- **Claims supported**: C01, C02, C03, C04

## scFoundation runner
- **File(s) in repo**: [`benchmark/src/run_scfoundation.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_scfoundation.py)
- **Nature**: Python script
- **What it does / contains**: Fine-tunes scFoundation through its GEARS-based API (batch 6, accumulation 5, hidden 512, `maeautobin`, `finetune_method="frozen"`, lr 0.01; lines 63–75); excludes conditions IER5L+ctrl and LYL1+IER5L (lines 51–53); `--epochs` default 15 (line 22), set to 5 in the job.
- **How to use / run**: `wrap_scripts.R::scfoundation_combinatorial_prediction` (double benchmark only)
- **Claims supported**: C01, C02, C08

## GEARS runner
- **File(s) in repo**: [`benchmark/src/run_gears.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_gears.py)
- **Nature**: Python script
- **What it does / contains**: Trains GEARS (hidden_size 64, line 65; batch 32/128, line 61; epochs default 20, line 13) on the given split and predicts held-out conditions.
- **How to use / run**: `wrap_scripts.R::gears_combinatorial_prediction`
- **Claims supported**: C01, C02, C04

## CPA runner
- **File(s) in repo**: [`benchmark/src/run_cpa.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_cpa.py)
- **Nature**: Python script
- **What it does / contains**: Runs CPA per its combinatorial CRISPR tutorial (model and trainer parameters lines 85–125; `valid_split='test'`, `test_split='ood'`, lines 127–133; max_epochs 2000, batch 2048, early stopping patience 5, lines 136–143).
- **How to use / run**: `wrap_scripts.R::cpa_prediction`
- **Claims supported**: C01, C02, C09

## Geneformer runner
- **File(s) in repo**: [`benchmark/src/run_geneformer.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_geneformer.py)
- **Nature**: Python script
- **What it does / contains**: Fine-tunes Geneformer on perturbation labels, uses its InSilicoPerturber ('overexpress' for doubles, 'delete' for singles, set in the job), and decodes perturbed embeddings with `Ridge(fit_intercept = True)` (lines 282–290).
- **How to use / run**: `wrap_scripts.R::geneformer_prediction`
- **Claims supported**: C01, C02, C04

## UCE runner
- **File(s) in repo**: [`benchmark/src/run_uce.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_uce.py)
- **Nature**: Python script
- **What it does / contains**: Builds 100 control cells (line 76), overwrites perturbed genes with ground-truth values (lines 80–91), embeds with UCE 4-layer or 33-layer (lines 95–118) and decodes with ridge regression (lines 150–158).
- **How to use / run**: `wrap_scripts.R::uce_prediction` with `model_type` 4layers or 33layers
- **Claims supported**: C01, C02, C04

## scBERT runner
- **File(s) in repo**: [`benchmark/src/run_scbert.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_scbert.py)
- **Nature**: Python script
- **What it does / contains**: Fine-tunes scBERT on perturbation labels (`--finetuning_epochs` default 100, line 19; log2 normalisation, line 96; subsample 5,000 cells, line 102), uses the same input-overwrite approach as UCE, and decodes with ridge regression (lines 207–215).
- **How to use / run**: `wrap_scripts.R::scbert_prediction`
- **Claims supported**: C01, C02, C04

## scBERT fine-tuning (modified)
- **File(s) in repo**: [`benchmark/src/finetune_modified.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/finetune_modified.py)
- **Nature**: Python script
- **What it does / contains**: Modified copy of scBERT's fine-tuning script used by `run_scbert.py` (model weights loaded with `strict=False`, line 165).
- **How to use / run**: Invoked from `run_scbert.py`
- **Claims supported**: C01, C04

## scBERT embedding extraction (modified)
- **File(s) in repo**: [`benchmark/src/attn_sum_save_modified.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/attn_sum_save_modified.py)
- **Nature**: Python script
- **What it does / contains**: Modified copy of scBERT's attention/embedding script (loads weights with `strict=False`, line 70).
- **How to use / run**: Invoked from `run_scbert.py`
- **Claims supported**: C01, C04

## Additive baseline
- **File(s) in repo**: [`benchmark/src/run_additive_model.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_additive_model.py)
- **Nature**: Python script
- **What it does / contains**: Predicts each double perturbation as control plus the sum of single-perturbation changes (`sum_single_predictions`, lines 49–53).
- **How to use / run**: `wrap_scripts.R::additive_model_combinatorial_prediction`
- **Claims supported**: C01, C08, C09

## Ground truth extraction
- **File(s) in repo**: [`benchmark/src/run_ground_truth_for_combinatorial_perturbations.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_ground_truth_for_combinatorial_perturbations.py)
- **Nature**: Python script
- **What it does / contains**: Writes the observed per-condition mean expression (and a spread estimate computed as std / n, line 45).
- **How to use / run**: `wrap_scripts.R::ground_truth_combinatorial_prediction`
- **Claims supported**: C01, C02

## Mean baseline
- **File(s) in repo**: [`benchmark/src/run_mean_prediction.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_mean_prediction.R)
- **Nature**: R script
- **What it does / contains**: Predicts every perturbation as the mean of the training pseudobulks (line 54).
- **How to use / run**: `wrap_scripts.R::mean_prediction`
- **Claims supported**: C04

## Linear model (with optional pretrained embeddings)
- **File(s) in repo**: [`benchmark/src/run_linear_pretrained_model.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_linear_pretrained_model.R)
- **Nature**: R script
- **What it does / contains**: Fits $Y \approx G W P^T + b$ with two-sided ridge (`solve_y_axb`, lines 33–57; λ default 0.1, K default 10, lines 8–9); G and P from PCA of training data, random, identity, zero, or a file (lines 95–133); prediction at line 160.
- **How to use / run**: `wrap_scripts.R::linear_pretrained_model_prediction` with `gene_embedding` / `pert_embedding` arguments
- **Claims supported**: C04, C05, C06, C09

## Transfer prediction (not used in the published job list)
- **File(s) in repo**: [`benchmark/src/run_transfer_perturbation_prediction.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_transfer_perturbation_prediction.R)
- **Nature**: R script
- **What it does / contains**: Alternative transfer model with a reference dataset (`--pca_dim` default 30, line 9; ridge 0.1, line 10). It is not called in `run_perturbation_benchmark.R`; a wrapper exists in `wrap_scripts.R` (line 125).
- **How to use / run**: `wrap_scripts.R::transfer_perturbation_prediction`
- **Claims supported**: none (unused)

## scGPT gene embedding extraction
- **File(s) in repo**: [`benchmark/src/extract_gene_embedding_scgpt.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/extract_gene_embedding_scgpt.py)
- **Nature**: Python script
- **What it does / contains**: Loads the pretrained scGPT model and writes `model.encoder` embeddings of all vocabulary genes (lines 103–109).
- **How to use / run**: `wrap_scripts.R::scgpt_extract_embedding`
- **Claims supported**: C05

## scFoundation gene embedding extraction
- **File(s) in repo**: [`benchmark/src/extract_gene_embedding_scfoundation.py`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/extract_gene_embedding_scfoundation.py)
- **Nature**: Python script
- **What it does / contains**: Reads `ckp['gene']['state_dict']['model.pos_emb.weight']` from the scFoundation checkpoint (line 24) and writes it with gene names.
- **How to use / run**: `wrap_scripts.R::scfoundation_extract_embedding`
- **Claims supported**: C05

## GEARS GO perturbation embedding
- **File(s) in repo**: [`benchmark/src/extract_pert_embedding_from_gears.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/extract_pert_embedding_from_gears.R)
- **Nature**: R script
- **What it does / contains**: Builds a weighted graph from GEARS' `go_essential_all.csv` similarities and computes `igraph::embed_adjacency_matrix(gr, no = 2, ...)` (lines 23–31).
- **How to use / run**: `wrap_scripts.R::gears_extract_pert_embedding`
- **Claims supported**: C05

## Reference-data PCA perturbation embedding
- **File(s) in repo**: [`benchmark/src/extract_pert_embedding_pca.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/extract_pert_embedding_pca.R)
- **Nature**: R script
- **What it does / contains**: PCA (`irlba`, default 10 dimensions, line 7) of the reference dataset's perturbation pseudobulks; writes P (lines 43–49).
- **How to use / run**: `wrap_scripts.R::pca_extract_pert_embedding`
- **Claims supported**: C05, C06

## Prediction collector
- **File(s) in repo**: [`benchmark/src/collect_perturbation_predictions.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/collect_perturbation_predictions.R)
- **Nature**: R script
- **What it does / contains**: Gathers all per-job predictions into one RDS for the notebooks.
- **How to use / run**: `wrap_scripts.R::collect_perturbation_predictions`
- **Claims supported**: all

## Benchmark job definitions
- **File(s) in repo**: [`benchmark/submission/run_perturbation_benchmark.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/submission/run_perturbation_benchmark.R)
- **Nature**: R script
- **What it does / contains**: Defines every single-perturbation job (lines 8–54, incl. LM variants lines 32–39) and double-perturbation job (lines 56–89; scFoundation epochs = 5, line 74); launches double jobs for seeds 1:5 (line 92) and single jobs for seeds 1:2 (line 100); writes job resource statistics (line 139).
- **How to use / run**: Run interactively in R on the cluster
- **Claims supported**: all

## Cluster job wrappers
- **File(s) in repo**: [`benchmark/submission/wrap_scripts.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/submission/wrap_scripts.R)
- **Nature**: R script
- **What it does / contains**: One function per job type with its duration, memory and GPU request (lines 5–134).
- **How to use / run**: Sourced by `run_perturbation_benchmark.R`
- **Claims supported**: all

## Double perturbation analysis notebook
- **File(s) in repo**: [`notebooks/double_perturbation_analysis.Rmd`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/notebooks/double_perturbation_analysis.Rmd)
- **Nature**: R Markdown
- **What it does / contains**: Metrics on the 1,000 most expressed genes, interaction calling with `locfdr` (lines 395–431), TPR/FDP curves (line 732), mosaic plots (line 783), reoccurrence (lines 1210–1280), HBG2/HBZ (lines 1303–1347), resource usage (lines 1388–1430); produces Fig. 1 and Extended Data Figs. 2–6, 10.
- **How to use / run**: `render_notebooks.sh` (rmarkdown::render)
- **Claims supported**: C01, C02, C03, C07, C08

## Single perturbation analysis notebook
- **File(s) in repo**: [`notebooks/single_perturbation_analysis.Rmd`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/notebooks/single_perturbation_analysis.Rmd)
- **Nature**: R Markdown
- **What it does / contains**: Common perturbation set (lines 89–120), Fig. 2 beeswarms and forest plot with bootstrap (lines 496–560), Pearson delta and gene-set curves, K562/RPE1 transfer analysis (lines 600–720); produces Fig. 2 and Extended Data Figs. 8–9.
- **How to use / run**: `render_notebooks.sh`
- **Claims supported**: C04, C05, C06, C07

## Dataset overview notebook
- **File(s) in repo**: [`notebooks/dataset_overview.Rmd`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/notebooks/dataset_overview.Rmd)
- **Nature**: R Markdown
- **What it does / contains**: Dataset table (Extended Data Fig. 1a), UMAPs and target-gene arrows (Extended Data Fig. 1b,c) and variance histograms with a pseudo-log axis (Extended Data Fig. 7, lines 281 and 366).
- **How to use / run**: `render_notebooks.sh`
- **Claims supported**: C03

## Plot utilities
- **File(s) in repo**: [`notebooks/util.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/notebooks/util.R)
- **Nature**: R script
- **What it does / contains**: Plot assembly and saving helpers (`plot_assemble`, `save_plot`, `add_plot`, `add_text`) and `unnest_named_lists` (line 302).
- **How to use / run**: Sourced by the notebooks
- **Claims supported**: none

## Notebook rendering script
- **File(s) in repo**: [`render_notebooks.sh`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/render_notebooks.sh)
- **Nature**: Shell script
- **What it does / contains**: Renders the three notebooks to HTML with R 4.4.
- **How to use / run**: `sh render_notebooks.sh`
- **Claims supported**: none

## Project copy script
- **File(s) in repo**: [`copy_benchmark_project.sh`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/copy_benchmark_project.sh)
- **Nature**: Shell script
- **What it does / contains**: rsync-based copy of the benchmark project between machines (filters for code files).
- **How to use / run**: Developer utility
- **Claims supported**: none

## R environment (analysis)
- **File(s) in repo**: [`renv.lock`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/renv.lock)
- **Nature**: renv lockfile
- **What it does / contains**: Pinned R 4.4.1 package versions for the notebooks (e.g. locfdr 1.1-8, igraph 2.1.4, glmGamPoi 1.16.0, irlba (pinned)).
- **How to use / run**: `renv::restore()`
- **Claims supported**: all

## R environment (benchmark)
- **File(s) in repo**: [`benchmark/renv.lock`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/renv.lock)
- **Nature**: renv lockfile
- **What it does / contains**: Pinned R package versions for the benchmark scripts (igraph 2.0.3 here).
- **How to use / run**: `renv::restore()` in `benchmark/`
- **Claims supported**: all

## renv activation
- **File(s) in repo**: [`renv/activate.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/renv/activate.R), [`benchmark/renv/activate.R`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/renv/activate.R), [`renv/settings.json`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/renv/settings.json)
- **Nature**: R scripts / config
- **What it does / contains**: renv bootstrap files loaded by the project's R profile.
- **How to use / run**: Loaded automatically by R
- **Claims supported**: none

## Conda environment: CPA
- **File(s) in repo**: [`benchmark/conda_environments/cpa_env3.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/cpa_env3.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, cpa-tools 0.8.8, torch 2.0.0.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01

## Conda environment: scGPT
- **File(s) in repo**: [`benchmark/conda_environments/flashattn_env.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/flashattn_env.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, scgpt 0.2.1, cell-gears 0.0.2, flash-attn 1.0.4, torch 1.13.1+cu117.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01, C04, C05

## Conda environment: GEARS
- **File(s) in repo**: [`benchmark/conda_environments/gears_env2.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/gears_env2.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, cell-gears 0.1.2, torch 2.3.0.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01, C04

## Conda environment: Geneformer
- **File(s) in repo**: [`benchmark/conda_environments/geneformer_env.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/geneformer_env.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, geneformer 0.1.0, transformers 4.47.0, torch 2.3.0.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01, C04

## Conda environment: scBERT
- **File(s) in repo**: [`benchmark/conda_environments/scbert_env.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/scbert_env.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, transformers 4.47.0, torch 2.3.0.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01, C04

## Conda environment: scFoundation
- **File(s) in repo**: [`benchmark/conda_environments/scfoundation_env.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/scfoundation_env.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, torch 2.0.1+cu117.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01, C05

## Conda environment: UCE
- **File(s) in repo**: [`benchmark/conda_environments/uce_env.yml`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/conda_environments/uce_env.yml)
- **Nature**: conda env file
- **What it does / contains**: Python 3.10.14, torch 2.1.1.
- **How to use / run**: `conda env create -f ...`
- **Claims supported**: C01, C04

## Project and R profile files
- **File(s) in repo**: [`perturbation_prediction-figures.Rproj`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/perturbation_prediction-figures.Rproj), [`.Rprofile`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/.Rprofile), [`benchmark/.Rprofile`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/.Rprofile), [`.renvignore`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/.renvignore), [`.gitignore`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/.gitignore), [`renv/.gitignore`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/renv/.gitignore)
- **Nature**: RStudio project / config
- **What it does / contains**: RStudio project file and R start-up profiles (activate renv); ignore lists.
- **How to use / run**: Opened by RStudio / R
- **Claims supported**: none

## Documentation
- **File(s) in repo**: [`README.md`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/README.md), [`benchmark/README.md`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/README.md), [`LICENSE.md`](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/LICENSE.md)
- **Nature**: Markdown
- **What it does / contains**: Repository overview and benchmark setup instructions (R 4.4.1; scFoundation fine-tuning note at `benchmark/README.md:11`); licence.
- **How to use / run**: Read
- **Claims supported**: none
