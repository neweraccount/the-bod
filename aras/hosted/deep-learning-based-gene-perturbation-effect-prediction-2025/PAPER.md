---
title: "Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines"
authors: ["Constantin Ahlmann-Eltze", "Wolfgang Huber", "Simon Anders"]
year: 2025
venue: "Nature Methods 22, 1657–1661 (Brief Communication)"
doi: "10.1038/s41592-025-02772-6"
ara_version: "1.0"
domain: "Computational biology — benchmarking deep learning and single-cell foundation models for predicting transcriptomic effects of genetic perturbations (Perturb-seq)"
keywords: ["perturbation prediction", "single-cell foundation models", "benchmarking", "linear baseline", "genetic interactions", "Perturb-seq", "CRISPR", "scGPT", "GEARS", "transfer learning"]
claims_summary:
  - "Adding single-perturbation log fold changes predicts double-perturbation transcriptomes better than all tested deep learning models (C01)."
  - "No model identifies genetic interactions better than the 'no change' baseline; predicted synergies are rare and rarely correct; the paper says all models mostly predicted buffering, but its Fig. 1f shows opposite predictions outnumbering buffering for scFoundation, Geneformer* and CPA (C02, D18)."
  - "Several models' predictions barely vary across perturbations, so their top 'interactions' concentrate on strongly responding genes such as HBG2 and HBZ (C03)."
  - "For unseen single perturbations no deep learning model consistently beats the training mean or a low-rank linear model (C04)."
  - "In a linear decoder, perturbation embeddings from a reference Replogle screen (another cell line for the two Replogle datasets, the same cell line, K562, for Adamson) give the largest and most consistent gain; atlas-pretrained gene embeddings give a smaller one (C05)."
  - "Cell-line transfer is worse for genes and targets that are differentially expressed between the lines (C06)."
  - "Under none of the alternative error metrics or read-out gene sets shown does a deep learning model consistently beat the baselines, although single dataset–metric exceptions exist, e.g. GEARS on Replogle K562 and Adamson L2 (C07)."
  - "On the double-perturbation task, substantial fine-tuning compute bought no accuracy over closed-form baselines (C08)."
  - "Published comparisons against baselines unsuited to the task \"may have happened to be particularly ‘easy’\" and may overstate deep learning performance (C09)."
abstract: "Recent research in deep-learning-based foundation models promises to learn representations of single-cell data that enable prediction of the effects of genetic perturbations. Here we compared five foundation models and two other deep learning models against deliberately simple baselines for predicting transcriptome changes after single or double perturbations. None outperformed the baselines, which highlights the importance of critical benchmarking in directing and evaluating method development."
license: CC-BY-4.0
source_license_url: "https://creativecommons.org/licenses/by/4.0/"
code_repository: "https://github.com/const-ae/linear_perturbation_prediction-Paper/tree/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9"
received: "2024-10-11"
accepted: "2025-06-24"
published: "2025-08-04"
---

# Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines

## Overview
The paper benchmarks five single-cell foundation models (scGPT, scFoundation, and — repurposed with a ridge-regression decoder — scBERT, Geneformer and UCE) and two dedicated deep learning models (GEARS, CPA) on two tasks: predicting the transcriptome after double gene perturbations (Norman et al., K562 CRISPRa) and after unseen single perturbations (Replogle K562 and RPE1, Adamson K562; CRISPRi). The bar is set by deliberately simple baselines: 'no change' and 'additive' (sum of single-perturbation log fold changes) for double perturbations, and the training mean and a bilinear linear model Y ≈ G W Pᵀ + b for single perturbations. No deep learning model beat the additive baseline, none identified genetic interactions better than 'no change', and none consistently beat the mean or linear baseline on unseen single perturbations, despite days of GPU fine-tuning for some models.

Swapping the models' pretrained gene or perturbation embeddings into the linear model gave results as good as or better than scGPT's and GEARS' own decoders, according to the paper. Only a perturbation embedding learned from a reference Replogle screen consistently improved on all other models. The reference was the other cell line for the two Replogle datasets but the same cell line (K562) for Adamson, so cross-cell-line transfer is tested on two datasets; between K562 and RPE1 its benefit shrank for genes differentially expressed between the cell lines. The authors conclude that pretraining on single-cell atlas data gives little benefit for this task, that pretraining on perturbation data helps, and that the foundation models' goal of predicting not-yet-performed experiments is "still elusive". This ARA cross-checks the paper against the code at the pinned commit and the publisher's Source Data; 18 paper–code or internal discrepancies are listed in `logic/solution/constraints.md` (D1–D18).

## Layer Index

### Cognitive Layer (`/logic`)
| File | Description |
|------|-------------|
| [problem.md](logic/problem.md) | 5 observations → 3 gaps → key insight; 4 assumptions |
| [claims.md](logic/claims.md) | 9 falsifiable claims (C01–C09) with verbatim number sources |
| [concepts.md](logic/concepts.md) | 11 concepts (additive expectation, baselines, bilinear linear model, metrics, interaction definitions) |
| [experiments.md](logic/experiments.md) | 9 experiments (E01–E09) |
| [related_work.md](logic/related_work.md) | All 34 references as typed RW blocks (RW01–RW34) |
| [solution/constraints.md](logic/solution/constraints.md) | Boundary conditions, assumptions, limitations, and 18 paper–code or internal discrepancies (D1–D18) |
| [solution/benchmark_design.md](logic/solution/benchmark_design.md) | Datasets, splits, models, baselines, metrics, workflow |
| [solution/linear_model.md](logic/solution/linear_model.md) | Bilinear linear model, embedding substitution, code mapping |
| [solution/interaction_analysis.md](logic/solution/interaction_analysis.md) | Empirical-null interaction calling and TPR–FDP scoring |
| [solution/heuristics.md](logic/solution/heuristics.md) | 6 stated practical choices (H01–H06) |

### Physical Layer (`/src`)
| File | Description | Claims |
|------|-------------|--------|
| [environment.md](src/environment.md) | R 4.4.1 / Python 3.10, per-model conda environments, GPUs, data sources, seeds | all |
| [artifacts.md](src/artifacts.md) | Pointer index to every code and configuration file of the repository at commit `bfa6eeea…` (40 entries) | C01–C09 |
| [configs/models.md](src/configs/models.md) | Per-parameter settings of the linear model, baselines and deep learning models | C01, C04, C05 |

### Data (`/data`)
| File | Description |
|------|-------------|
| [dataset.md](data/dataset.md) | The four public datasets: provenance, size, download links |
| [preprocessing.md](data/preprocessing.md) | Splits, pseudobulking, model-specific input conversions, evaluation gene set |

### Exploration Graph (`/trace`)
| File | Description |
|------|-------------|
| [exploration_tree.yaml](trace/exploration_tree.yaml) | 27-node research DAG (4 questions, 9 experiments, 12 decisions, 2 dead ends), from the paper and the peer review file |

### Evidence (`/evidence`)
| File | Description |
|------|-------------|
| [README.md](evidence/README.md) | Full index of 0 numbered tables + 12 figures (2 main, 10 Extended Data), run records and supplementary files |
| [results/source_data_index.md](evidence/results/source_data_index.md) | Source Data workbooks and repository copies |

### Visualisation
| File | Description |
|------|-------------|
| [trajectory.html](trajectory.html) | Interactive view of the exploration tree |
