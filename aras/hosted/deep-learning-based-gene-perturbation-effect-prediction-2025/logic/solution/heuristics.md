# Heuristics

Practical choices the paper states. Repo paths are at commit `bfa6eeea2bd145a1af2ec0127a2e808cc38456a9`; there is no `src/execution/` in this ARA (the code is indexed in `src/artifacts.md`).

## H01: Small ridge penalty on both sides of the bilinear fit
- **Rationale**: The normal equations for W invert $G^TG$ and $P^TP$; a ridge penalty λ = 0.1 is added "for numerical stability", not as a tuned regulariser.
- **Sensitivity**: Not specified in paper
- **Bounds**: Not specified in paper (only λ = 0.1 is used)
- **Code ref**: [`benchmark/src/run_linear_pretrained_model.R:9` «pa <- argparser::add_argument(pa, "--ridge_penalty", type = "numeric", default = 0.1, nargs = 1, help = "The ridge penalty")»; used at `benchmark/src/run_linear_pretrained_model.R:45`]
- **Source**: Methods, single perturbation benchmark setup: «where we use a ridge penalty of λ = 0.1 for numerical stability»

## H02: Cap fine-tuning time instead of tuning epochs
- **Rationale**: Fine-tuning was limited to 3 days of wall time; for scFoundation this meant five epochs (the runner's default is 15, overridden to 5 in the job definition).
- **Sensitivity**: Not specified in paper
- **Bounds**: 3 days per run
- **Code ref**: [`benchmark/submission/run_perturbation_benchmark.R:74` «scfoundation = scfoundation_combinatorial_prediction(c(list(epochs = 5),default_params),, dep_jobs = list(config_job), memory = mem)»; default at `benchmark/src/run_scfoundation.py:22`]
- **Source**: Methods, software versions and parameters: «We limited the fine-tuning time to 3 days, which meant that we trained scFoundation for five epochs.»

## H03: Give zero-shot models their best-case input even at the risk of leakage
- **Rationale**: UCE and scBERT have no in silico perturbation function, so the perturbed genes' rows in control cells are overwritten with values from the ground-truth (test) expression; this favours these models rather than understating them.
- **Sensitivity**: Not specified in paper
- **Bounds**: Not specified in paper
- **Code ref**: [`benchmark/src/run_uce.py:89` «# This leaking some of the test data to the model. But it is still more elegant»; overwrite at `benchmark/src/run_uce.py:91`]
- **Source**: Methods: «We, thus, tried to ensure that we tested the model under the best conditions, accepting that test data leakage could theoretically give the model an advantage over the other models.»

## H04: Use defaults and tutorials, and ask the model authors to review the code
- **Rationale**: To avoid understating any model through wrong or suboptimal use, each model was run "as much as possible" with default parameters and tutorial code, and the original authors were asked to review it. When the CPA authors' fix performed worse, the original code was kept.
- **Sensitivity**: Not specified in paper
- **Bounds**: Not specified in paper
- **Code ref**: [`benchmark/src/run_cpa.py`, `benchmark/src/run_scgpt.py` (tutorial settings, e.g. `lr = 1e-4` at line 111)]
- **Source**: Methods: «We used each model, as much as possible, with their default parameters.»; «The authors of CPA perceived a problem with our code and submitted a fix; however, as the new code had worse performance than the original version, here we report results of the original code.»

## H05: Score on the most highly expressed genes
- **Rationale**: Errors are computed on the 1,000 genes most highly expressed in the control condition; sorting by differential expression would need the ground truth and cannot be used in practice. Robustness to this choice is shown in Extended Data Figs. 2b and 8b.
- **Sensitivity**: the overall conclusion (no deep learning model consistently beats the baselines) is the same for all n shown (Extended Data Figs. 2b, 8b), but the ranking at individual n can change: e.g. on Adamson at n = 10 GEARS and scBERT* are below both single-perturbation baselines, and with genes sorted by differential expression scGPT is lowest on Replogle K562 for small n (C07); absolute errors grow with n
- **Bounds**: n from 1 to all genes examined
- **Code ref**: [`notebooks/double_perturbation_analysis.Rmd:139` (filter `expr_rank <= 1000`)]
- **Source**: Methods, evaluation metrics: «between the observed expression values and predictions for the 1,000 most highly expressed genes in the control condition»

## H06: Compare all models on a common set of perturbations
- **Rationale**: Not every model can predict every unseen perturbation (e.g. the LM with P from training needs the target gene among the read-out genes), so the analysis is restricted to perturbations predicted by all models.
- **Sensitivity**: Not specified in paper
- **Bounds**: Not specified in paper
- **Code ref**: [`notebooks/single_perturbation_analysis.Rmd:94` (`valid_perts`)]
- **Source**: Methods: «To evaluate all models on a consistent set of perturbations, we restricted our analysis to those perturbations for which we had predictions from all models»
