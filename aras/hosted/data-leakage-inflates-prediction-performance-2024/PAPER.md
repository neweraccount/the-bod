---
title: "Data leakage inflates prediction performance in connectome-based machine learning models"
authors: ["Matthew Rosenblatt", "Link Tejavibulya", "Rongtao Jiang", "Stephanie Noble", "Dustin Scheinost"]
year: 2024
venue: "Nature Communications 15, 1829"
doi: "10.1038/s41467-024-46150-w"
ara_version: "1.0"
domain: "Neuroimaging; machine learning methodology (connectome-based prediction, cross-validation, data leakage)"
keywords: ["data leakage", "connectome-based prediction", "functional connectivity", "structural connectivity", "cross-validation", "feature selection", "ComBat", "covariate regression", "family structure", "reproducibility"]
license: CC-BY-4.0
source_license_url: "http://creativecommons.org/licenses/by/4.0/"
claims_summary:
  - "C01: Selecting features on the whole dataset before cross-validation inflates connectome-based prediction performance; with ridge it was largest for the weakly predictable phenotype (attention problems) in every dataset."
  - "C02: Duplicating participants so copies can fall in both training and test folds inflates performance, more as the duplicated fraction grows."
  - "C03: Regressing covariates out on pooled training and test data lowered performance compared with within-fold regression."
  - "C04: Pooled ComBat site correction had little effect within single, harmonised multi-site studies."
  - "C05: Ignoring family structure had little effect in full datasets, inflated performance modestly in a twin subset, and in a simulation tended to inflate it slightly more as the share of related participants grew."
  - "C06: Inflating leaks tended to affect weakly predictable phenotypes more (rank correlation about -0.7 over 12 dataset x phenotype cells), with exceptions such as ABCD and the twin analysis; the paper says leakage 'may moreso affect' weak brain-behavior associations and tested only three phenotypes."
  - "C07: At N = 100-400 the effect of a leak on a single evaluation varied widely in both directions; the median over repeated cross-validation narrowed it."
  - "C08: Leakage changed learned ridge coefficients and selected networks, so it can affect interpretation."
  - "C09: The paper attributes smaller feature-leakage effects in ABCD to its large sample; Source Data show the exception of age."
  - "C10: The ordering of leakage effects was similar for ridge, SVR and CPM and for functional and structural connectomes, with model-dependent sizes."
  - "C11: Omitting covariate regression, a legitimate choice, changed r and q2 (sometimes in opposite directions) and coefficients."
  - "C12: Leaky z-scoring of the phenotype is invisible to r and q2; it was dropped from the paper but remains in code and Source Data."
abstract: "Predictive modeling is a central technique in neuroimaging to identify brain-behavior relationships and test their generalizability to unseen data. However, data leakage undermines the validity of predictive models by breaching the separation between training and test data. Leakage is always an incorrect practice but still pervasive in machine learning. Understanding its effects on neuroimaging predictive models can inform how leakage affects existing literature. Here, we investigate the effects of five forms of leakage–involving feature selection, covariate correction, and dependence between subjects–on functional and structural connectome-based machine learning models across four datasets and three phenotypes. Leakage via feature selection and repeated subjects drastically inflates prediction performance, whereas other forms of leakage have minor effects. Furthermore, small datasets exacerbate the effects of leakage. Overall, our results illustrate the variable effects of leakage and underscore the importance of avoiding data leakage to improve the validity and reproducibility of predictive modeling."
---

# Data leakage inflates prediction performance in connectome-based machine learning models

## Overview
The paper measures how five forms of data leakage change connectome-based prediction. Each leaky pipeline differs from a non-leaky gold standard (ridge regression, 5-fold cross-validation over 100 seeds, within-fold covariate regression, ComBat and feature selection, family-aware splits) in one step by design; in the code, leaky feature selection and subject leakage each differ in a second respect (unadjusted features; row-level splits that ignore families). The benchmark covers four developmental datasets (ABCD, HBN, HCPD, PNC), three phenotypes of different predictability (age, matrix reasoning, attention problems), three models (ridge, SVR, CPM), functional and structural connectomes, and sample sizes from 100 to the full dataset.

Leaky feature selection and repeated subjects inflated performance strongly, with ridge most for the weakly predictable phenotype (attention problems); leaky covariate regression lowered performance; leaky site correction and family leakage had little effect in full datasets, although family leakage inflated performance in a twin-only subset. Small samples made the effect of a leak on a single evaluation highly variable. Leakage also changed learned coefficients. This ARA cross-checks the paper against its Source Data and code at commit 0980c68 and records 25 discrepancies (`evidence/results/discrepancies.md`).

## Layer Index

### Cognitive Layer (`/logic`)
| File | Description |
|------|-------------|
| [problem.md](logic/problem.md) | 5 observations, 4 gaps, key insight, assumptions |
| [claims.md](logic/claims.md) | 12 falsifiable claims (C01–C12) |
| [concepts.md](logic/concepts.md) | 17 defined concepts (leakage forms, ComBat, q², CPM, r_coef, MAE ratio, …) |
| [experiments.md](logic/experiments.md) | 10 experiment plans (E01–E10) |
| [related_work.md](logic/related_work.md) | 24 typed related-work entries plus all other cited references |
| [solution/pipeline.md](logic/solution/pipeline.md) | Gold-standard and leaky pipelines, Eqs. 1–7, code mapping |
| [solution/study_design.md](logic/solution/study_design.md) | Factors, levels and outcome measures |
| [solution/constraints.md](logic/solution/constraints.md) | Boundary conditions, assumptions, limitations, excluded leakage forms |
| [solution/heuristics.md](logic/solution/heuristics.md) | 6 practical recommendations stated in the paper (H01–H06) |

### Physical Layer (`/src`)
| File | Description | Claims |
|------|-------------|--------|
| [environment.md](src/environment.md) | Software versions (paper vs README), seeds, data access | C01–C12 |
| [artifacts.md](src/artifacts.md) | Pointer index to every file in the code repository at the pinned commit | C01–C12 |

### Data (`/data`)
| File | Description |
|------|-------------|
| [dataset.md](data/dataset.md) | Aggregate descriptives of ABCD, HBN, HCPD, PNC (no participant-level data) |
| [preprocessing.md](data/preprocessing.md) | Functional and structural connectome preprocessing |

### Exploration Graph (`/trace`)
| File | Description |
|------|-------------|
| [exploration_tree.yaml](trace/exploration_tree.yaml) | 23-node research DAG (questions, decisions, experiments, one dead end, two pivots) |
| [trajectory.html](trajectory.html) | Interactive view of the exploration tree |

### Evidence (`/evidence`)
| File | Description |
|------|-------------|
| [README.md](evidence/README.md) | Full index of 1 table + 24 figures (10 main, 14 supplementary) |
| [results/source_data_check.md](evidence/results/source_data_check.md) | Medians and Δ ranges recomputed from the Source Data workbook |
| [results/discrepancies.md](evidence/results/discrepancies.md) | 25 paper–data–code discrepancies (D01–D25) |
