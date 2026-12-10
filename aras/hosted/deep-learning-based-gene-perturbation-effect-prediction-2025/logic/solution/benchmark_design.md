# Benchmark design

## Double perturbation benchmark (Main text p. 1657; Methods "Double perturbation benchmark setup")
- **Data**: Norman et al. K562 CRISPRa, as reprocessed by scFoundation (figshare file 44477939); 100 single and 124 double perturbations plus control; 19,264 genes (Extended Data Fig. 1a: 19 264 × 84 143).
- **Split**: all single perturbations plus a random half of the doubles for training; the other half for testing; repeated five times with new random splits. In the code (`benchmark/src/prepare_perturbation_data.py:100-115`) the held-out half is further divided into 'test' and 'val' halves (`double_test` and `double_holdout`); the analysis evaluates both (`filter(train %in% c("test", "val"))`, `notebooks/double_perturbation_analysis.Rmd:172`), which gives the 62 evaluated doubles per split (Source Data: 31 test + 31 val per split).
- **Models**: scGPT 0.2.1 (tutorial), scFoundation (GEARS 0.0.2 fork, five epochs), GEARS 0.1.2, CPA 0.8.8 (tutorial for combinatorial CRISPR), Geneformer 0.1.0 (fine-tuned on perturbation labels + in silico perturbation, "overexpress" for double perturbations), UCE (commit 8227a65c, zero-shot, four-layer reported; 33-layer also run), scBERT (commit 262fd4b9, fine-tuned on perturbation labels). Geneformer, UCE and scBERT outputs are decoded by ridge regression (linear decoder).
- **Baselines**: 'no change' ($y^{\varnothing}$) and 'additive' ($y^A + y^B - y^{\varnothing}$). Neither uses double-perturbation data.
- **Metrics**: L2 on the 1,000 genes most expressed in control; Pearson delta; L2 for top-n genes by expression or differential expression; interaction detection (see `interaction_analysis.md`).

## Single perturbation benchmark (Main text p. 1659–1660; Methods "Single perturbation benchmark setup")
- **Data**: Replogle K562 and RPE1 (CRISPRi; 5,000 genes) and Adamson K562 (CRISPRi; 5,060 genes), as provided by GEARS (dataverse files 7458695, 7458694, 6154417).
- **Split**: GEARS 'simulation' test–training split (`pert_data.prepare_split(split = 'simulation', seed = args.seed)`, `benchmark/src/prepare_perturbation_data.py:119`), repeated twice (seeds 1:2, `benchmark/submission/run_perturbation_benchmark.R:100`).
- **Models**: scGPT, GEARS, Geneformer* (in silico "delete"), UCE*, scBERT*. scFoundation excluded (needs the exact pretraining gene set; most genes missing for Adamson/Replogle). CPA excluded (not designed for unseen perturbations).
- **Baselines**: 'mean' (training mean) and the linear model with G and P from the training data (`linear_model.md`).
- **Common set**: restricted to perturbations predicted by all models; Methods: 73 (Adamson), 398 (Replogle K562), 629 (Replogle RPE1) — see constraints D2 for how these relate to the Source Data.
- **Embedding substitution**: LM with G from scGPT or scFoundation, random G, P from GEARS, random P, P from a reference Replogle screen: the other cell line for Replogle K562 and RPE1, Replogle K562 (same cell line, different study) for Adamson (Fig. 2c).
- **Metrics**: L2 on the 1,000 most expressed genes; ratio to the mean baseline with 95% bootstrap interval (10,000 iterations, `set.seed(1)`; `notebooks/single_perturbation_analysis.Rmd:496,513-527`); Pearson delta; top-n gene curves.

## Fairness measures (Methods)
- Default parameters and tutorial code; original authors were contacted to review the code; the CPA authors' fix was not adopted because it performed worse.
- UCE/scBERT given ground-truth values for the perturbed genes (possible leakage in their favour).
- Fine-tuning capped at 3 days.

## Workflow (code)
1. `benchmark/src/prepare_perturbation_data.py` — download data, create splits.
2. `benchmark/submission/run_perturbation_benchmark.R` + `wrap_scripts.R` — define and submit one cluster job per model × dataset × seed.
3. `benchmark/src/run_*.py|R` — fit and predict per model; `collect_perturbation_predictions.R` — gather predictions.
4. `notebooks/*.Rmd` — metrics, figures and Source Data.
