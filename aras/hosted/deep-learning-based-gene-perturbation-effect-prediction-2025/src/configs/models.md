# Model and baseline settings

Values from the paper where it states them, otherwise from the code at commit `bfa6eeea2bd145a1af2ec0127a2e808cc38456a9` (paths relative to the repository root). The paper's general rule: «We used each model, as much as possible, with their default parameters.»

## Linear model: number of embedding dimensions K
- **Value**: 10
- **Rationale**: Not specified in paper
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: Methods («We fitted all linear models as described in the main text with K = 10»); `benchmark/src/run_linear_pretrained_model.R:8` (`--pca_dim` default 10)

## Linear model: ridge penalty λ
- **Value**: 0.1 (on both G and P sides)
- **Rationale**: "for numerical stability" (Methods)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: Methods; `benchmark/src/run_linear_pretrained_model.R:9`, used at lines 150–151

## Reference perturbation embedding (LM with P from Replogle): PCA dimensions
- **Value**: 10
- **Rationale**: Not specified in paper
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: Methods («we fitted a 10-dimensional PCA on the columns of the matrix with the perturbation means of the reference data»); `benchmark/src/extract_pert_embedding_pca.R:7`

## GEARS GO perturbation embedding dimensions
- **Value**: 2 (code); the paper implies K = 10 for all linear models
- **Rationale**: Not specified in paper
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/extract_pert_embedding_from_gears.R:31` (`no = 2`); discrepancy D6 in `logic/solution/constraints.md`

## Test–training splits
- **Value**: 5 random splits (double; seeds 1:5); 2 GEARS 'simulation' splits (single; seeds 1:2)
- **Rationale**: "To reduce stochastic effects on our results" (Methods)
- **Search range**: n/a
- **Sensitivity**: Not specified in paper
- **Source**: Methods; `benchmark/submission/run_perturbation_benchmark.R:92` and `:100`

## Read-out genes for evaluation
- **Value**: 1,000 most highly expressed genes in the control condition
- **Rationale**: Not specified in paper; alternatives shown in Extended Data Figs. 2b, 8b
- **Search range**: n = 1 to all genes (Extended Data Figs. 2b, 8b)
- **Sensitivity**: the overall conclusion is the same for all n shown, but the ranking at individual n and datasets can change (exceptions listed in C07, `logic/claims.md`)
- **Source**: Methods, evaluation metrics; `notebooks/double_perturbation_analysis.Rmd:139`

## scFoundation fine-tuning epochs
- **Value**: 5 (runner default 15)
- **Rationale**: 3-day fine-tuning cap (Methods)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: Methods; `benchmark/submission/run_perturbation_benchmark.R:74`; `benchmark/src/run_scfoundation.py:22`

## scFoundation fine-tuning settings
- **Value**: batch_size 6, accumulation_steps 5, hidden_size 512, model_type "maeautobin", bin_set "autobin_resolution_append", finetune_method "frozen", lr 0.01
- **Rationale**: Taken from scFoundation's Norman run script (code comment at line 62)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_scfoundation.py:63-75`

## scGPT fine-tuning settings
- **Value**: lr 1e-4, batch_size 64, eval_batch_size 64, epochs 15 (default), early_stop 5, patience 1 (default), pool_size 100 (default)
- **Rationale**: "the same parameters and code as in their tutorial for perturbation prediction" (Methods)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_scgpt.py:45-47`, `:111-116`

## GEARS training settings
- **Value**: epochs 20 (default), hidden_size 64, batch_size 32, test_batch_size 128
- **Rationale**: Not specified in paper (defaults)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_gears.py:13`, `:61`, `:65`

## CPA training settings
- **Value**: max_epochs 2000, batch_size 2048, early_stopping_patience 5, check_val_every_n_epoch 5; model and trainer parameters as in `run_cpa.py` lines 85–125; validation split = 'test'
- **Rationale**: "the code from their tutorial on how to predict combinatorial CRISPR perturbations on the Norman dataset" (Methods)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_cpa.py:85-143`

## Geneformer in silico perturbation type
- **Value**: "overexpress" (double benchmark), "delete" (single benchmark)
- **Rationale**: Not specified in paper
- **Search range**: n/a
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/submission/run_perturbation_benchmark.R:67` and `:25`

## UCE model size
- **Value**: 4 layers reported (33 layers also run)
- **Rationale**: «as we found no performance difference between the four-layer and 33-layer versions» (Methods)
- **Search range**: {4, 33} layers
- **Sensitivity**: low (per paper)
- **Source**: Methods; `benchmark/submission/run_perturbation_benchmark.R:68-69`

## UCE control cells
- **Value**: 100 randomly drawn control cells, perturbed genes overwritten with ground-truth values
- **Rationale**: UCE has no in silico perturbation; best-case input (Methods)
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_uce.py:76`, `:88-91`

## scBERT fine-tuning
- **Value**: finetuning_epochs 100 (default), log2 normalisation, subsample to 5,000 cells
- **Rationale**: Code comment: "scBERT has a default of 100"
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_scbert.py:19`, `:96`, `:102`

## Linear decoder for Geneformer, UCE, scBERT
- **Value**: scikit-learn `Ridge(fit_intercept = True)` (default alpha)
- **Rationale**: Methods: ridge regression from perturbed embeddings to expression
- **Search range**: Not specified in paper
- **Sensitivity**: Not specified in paper
- **Source**: `benchmark/src/run_geneformer.py:283`, `benchmark/src/run_uce.py:151`, `benchmark/src/run_scbert.py:208`

## Interaction calling
- **Value**: `locfdr` nulltype 1, `set.seed(1)`, thresholds at local fdr closest to 0.05
- **Rationale**: Efron's empirical null (Methods)
- **Search range**: n/a
- **Sensitivity**: Not specified in paper
- **Source**: `notebooks/double_perturbation_analysis.Rmd:410-427`

## Bootstrap for Fig. 2c
- **Value**: 10,000 iterations, `set.seed(1)`, 95% percentile interval
- **Rationale**: Not specified in paper
- **Search range**: n/a
- **Sensitivity**: Not specified in paper
- **Source**: `notebooks/single_perturbation_analysis.Rmd:496`, `:513`, `:526`
