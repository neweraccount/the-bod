# Related Work

All 34 references of the paper are listed, in the paper's numbering (ref N). DOIs are as given in the paper's reference list; "Not given in paper" where the reference has none. Type vocabulary: imports (used as input or method), baseline (a compared method), refutes (a claim this paper's results contradict), bounds (prior or concurrent work whose findings bound or agree with this paper's), extends (this work builds on it).

## RW01: Cui et al., 2024 — scGPT (ref 7)
- **DOI**: 10.1038/s41592-024-02201-0
- **Type**: refutes
- **Delta**:
  - What changed: scGPT's claimed ability to predict perturbation effects is tested against no-change/additive (double) and mean/linear (single) baselines and does not beat them; scGPT's gene embedding is reused inside the linear model.
  - Why: The scGPT benchmark compared against GEARS and a linear model that, per this paper, reverts to predicting no change for unseen perturbations.
- **Claims affected**: C01, C02, C03, C04, C05, C09
- **Adopted elements**: Perturbation tutorial code and parameters; the Pearson delta metric; gene embeddings (encoder over the vocabulary).

## RW02: Hao et al., 2024 — scFoundation (ref 8)
- **DOI**: 10.1038/s41592-024-02305-7
- **Type**: refutes
- **Delta**:
  - What changed: scFoundation (run through its GEARS-based fine-tuning API, five epochs under a 3-day cap) does not beat the additive baseline for double perturbations; its gene embedding (`pos_emb.weight`) is reused in the linear model for single perturbations.
  - Why: scFoundation claims perturbation prediction; it could not be run end-to-end on the single-perturbation datasets because it requires the exact pretraining gene set.
- **Claims affected**: C01, C02, C03, C05, C08
- **Adopted elements**: The reprocessed Norman dataset; gene embedding weights.

## RW03: Roohani, Huang & Leskovec, 2024 — GEARS (ref 9)
- **DOI**: 10.1038/s41587-023-01905-6
- **Type**: refutes
- **Delta**:
  - What changed: GEARS is benchmarked on double and unseen single perturbations against simple baselines; its GO-based perturbation graph is converted into a perturbation embedding for the linear model.
  - Why: GEARS claims to extrapolate to unseen perturbations via shared Gene Ontology annotations.
- **Claims affected**: C01, C02, C04, C05
- **Adopted elements**: Data loaders and the single-perturbation datasets as provided by GEARS; the 'simulation' test–training split; the GO similarity graph.

## RW04: Lotfollahi et al., 2023 — CPA (ref 10)
- **DOI**: 10.15252/msb.202211517
- **Type**: baseline
- **Delta**:
  - What changed: CPA is run with its tutorial for combinatorial CRISPR perturbations on Norman; it is excluded from the single-perturbation benchmark because it is not designed for unseen perturbations.
  - Why: CPA had been used as a comparison in the GEARS/scGPT/scFoundation papers; this paper argues that this was an "easy" comparison.
- **Claims affected**: C01, C02, C09
- **Adopted elements**: CPA tutorial code; the original code was kept after the CPA authors proposed a fix that performed worse.

## RW05: Yang et al., 2022 — scBERT (ref 4)
- **DOI**: Not given in paper (Nat. Mach. Intell. 4, 852–866)
- **Type**: baseline
- **Delta**:
  - What changed: scBERT, designed for cell type annotation, is repurposed for perturbation prediction by fine-tuning on perturbation labels, perturbing the input in silico and decoding embeddings with a ridge regression.
  - Why: To test whether a foundation model not built for this task, combined with a linear decoder, does better.
- **Claims affected**: C01, C02, C03, C04
- **Adopted elements**: Code at commit 262fd4b9 with the authors' model weights.

## RW06: Theodoris et al., 2023 — Geneformer (ref 5)
- **DOI**: 10.1038/s41586-023-06139-9
- **Type**: baseline
- **Delta**:
  - What changed: Geneformer is fine-tuned on perturbation labels; its built-in in silico perturbation gives perturbed embeddings, decoded with a ridge regression.
  - Why: As for scBERT; also, Geneformer's authors excluded cancer cell lines from pretraining, which the paper names as a limitation of the datasets.
- **Claims affected**: C01, C02, C03, C04
- **Adopted elements**: Geneformer 0.1.0 and its InSilicoPerturber.

## RW07: Rosen et al., 2023 — Universal Cell Embeddings, UCE (ref 6)
- **DOI**: 10.1101/2023.11.28.568918 (bioRxiv preprint)
- **Type**: baseline
- **Delta**:
  - What changed: UCE is used zero-shot (four-layer version reported; no difference from 33 layers found); perturbed embeddings are made by overwriting the perturbed genes in control cells with ground-truth values, then decoded with a ridge regression.
  - Why: To give the model "the best conditions", accepting possible test-data leakage.
- **Claims affected**: C01, C02, C03, C04
- **Adopted elements**: UCE at commit 8227a65c.

## RW08: Norman et al., 2019 (ref 11)
- **DOI**: 10.1126/science.aax4438
- **Type**: imports
- **Delta**:
  - What changed: The CRISPRa single and double perturbation data in K562 are used, as reprocessed by scFoundation, for the double-perturbation benchmark and genetic-interaction analysis.
  - Why: The dataset was used in the publications presenting GEARS, scGPT and scFoundation.
- **Claims affected**: C01, C02, C03, C08
- **Adopted elements**: 100 single and 124 double perturbations, 19,264 genes.

## RW09: Replogle et al., 2022 (ref 13)
- **DOI**: 10.1016/j.cell.2022.05.013
- **Type**: imports
- **Delta**:
  - What changed: The K562 and RPE1 genome-scale Perturb-seq (CRISPRi) data, as provided by GEARS, are used for unseen single perturbations; each cell line's perturbation means also serve as pretraining data for the other.
  - Why: Used in the GEARS/scGPT/scFoundation publications; two cell lines enable the transfer test.
- **Claims affected**: C04, C05, C06
- **Adopted elements**: Replogle K562 and RPE1 essential-gene datasets (5,000 genes each).

## RW10: Adamson et al., 2016 (ref 14)
- **DOI**: 10.1016/j.cell.2016.11.048
- **Type**: imports
- **Delta**:
  - What changed: The Perturb-seq CRISPRi data in K562 (unfolded protein response screen), as provided by GEARS, are a third single-perturbation benchmark.
  - Why: Used in the GEARS/scGPT/scFoundation publications.
- **Claims affected**: C04, C05
- **Adopted elements**: 81 single perturbations, 5,060 genes.

## RW11: The Gene Ontology Consortium, 2023 (ref 12)
- **DOI**: 10.1093/genetics/iyad031
- **Type**: imports
- **Delta**:
  - What changed: GO annotations, via GEARS' gene-similarity graph, become a perturbation embedding for the linear model.
  - Why: To test whether the prior knowledge GEARS relies on helps a linear model.
- **Claims affected**: C05
- **Adopted elements**: GEARS' `go_essential_all` similarity file.

## RW12: Kernfeld et al., 2024 (ref 15)
- **DOI**: 10.1101/2023.07.28.551039 (bioRxiv preprint)
- **Type**: imports
- **Delta**:
  - What changed: Their suggestion to always predict the training average is added as the 'mean' baseline.
  - Why: It appeared while the paper was in revision and is even simpler than the linear model.
- **Claims affected**: C04
- **Adopted elements**: Mean baseline.

## RW13: Csendes et al., 2025 (ref 16)
- **DOI**: 10.1186/s12864-025-11600-2
- **Type**: imports
- **Delta**:
  - What changed: As ref 15, source of the 'mean' baseline; also an independent benchmark of foundation models for post-perturbation prediction.
  - Why: As ref 15.
- **Claims affected**: C04
- **Adopted elements**: Mean baseline.

## RW14: Efron, 2012 — Large-Scale Inference (ref 30)
- **DOI**: Not given in paper (Cambridge Univ. Press book)
- **Type**: imports
- **Delta**:
  - What changed: The empirical null approach (via `locfdr` 1.1-8) is applied to observed deviations from additivity to define genetic interactions at 5% FDR.
  - Why: The deviations form a narrow null peak plus heavy tails; an empirical null separates them.
- **Claims affected**: C02
- **Adopted elements**: Empirical null and local false discovery rate.

## RW15: Sussman et al., 2012 — adjacency spectral embedding (ref 31)
- **DOI**: Not given in paper (J. Am. Stat. Assoc. 107, 1119–1128)
- **Type**: imports
- **Delta**:
  - What changed: Spectral embedding is used to turn GEARS' GO graph into a perturbation embedding P.
  - Why: To obtain a low-dimensional vector per perturbation from a graph.
- **Claims affected**: C05
- **Adopted elements**: Adjacency spectral embedding (via igraph `embed_adjacency_matrix`).

## RW16: Csárdi & Nepusz, 2006 — igraph (ref 32)
- **DOI**: Not given in paper (InterJournal 1695)
- **Type**: imports
- **Delta**:
  - What changed: Software used for the spectral embedding.
  - Why: Implementation of ref 31.
- **Claims affected**: C05
- **Adopted elements**: igraph (R package; version 2.1.4 per the reporting summary).

## RW17: Märtens, Donovan-Maiye & Ferkinghoff-Borg, 2024 (ref 20)
- **DOI**: Not given in paper (ICLR 2024 MLGenX workshop; openreview.net/forum?id=eb3ndUlkt4)
- **Type**: bounds
- **Delta**:
  - What changed: Earlier study showing simple baselines outperform GEARS; this paper extends the comparison to foundation models and double perturbations.
  - Why: Consistent prior evidence.
- **Claims affected**: C04
- **Adopted elements**: None stated.

## RW18: Gaudelet et al., 2024 (ref 21)
- **DOI**: Not given in paper (ICLR 2024 MLGenX workshop; openreview.net/forum?id=Wj95feICkN)
- **Type**: bounds
- **Delta**:
  - What changed: As ref 20 (simple baselines outperform GEARS for unseen single or double perturbations).
  - Why: Consistent prior evidence.
- **Claims affected**: C01, C04
- **Adopted elements**: None stated.

## RW19: Kedzierska et al., 2025 (ref 17)
- **DOI**: 10.1186/s13059-025-03574-x
- **Type**: bounds
- **Delta**:
  - What changed: Zero-shot evaluation of single-cell foundation models on other tasks found negligible benefit; this paper finds the same for perturbation prediction.
  - Why: Context: foundation models vs simpler approaches.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW20: Boiarsky et al., 2023 (ref 18)
- **DOI**: 10.1101/2023.10.19.563100 (bioRxiv preprint)
- **Type**: bounds
- **Delta**:
  - What changed: As ref 17 (deep dive into scRNA-seq foundation models; negligible benefit on other tasks).
  - Why: Context.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW21: Liu et al., 2024 (ref 19)
- **DOI**: 10.1101/2023.09.08.555192 (bioRxiv preprint; the reference list also records 10.1002/advs.202514490)
- **Type**: bounds
- **Delta**:
  - What changed: As ref 17 (utilities of foundation models in single-cell analysis).
  - Why: Context.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW22: Wenteler et al., 2025 — PertEval-scFM (ref 22)
- **DOI**: Not given in paper (ICML 2025)
- **Type**: bounds
- **Delta**:
  - What changed: Concurrent benchmark released after this paper's preprint, also finding that deep learning models struggle to beat simple baselines.
  - Why: Independent agreement.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW23: Bendidi et al., 2024 (ref 23)
- **DOI**: Not given in paper (arXiv:2410.13956)
- **Type**: bounds
- **Delta**:
  - What changed: Concurrent benchmark ("one PCA still rules them all"); same direction of finding.
  - Why: Independent agreement.
- **Claims affected**: C04, C05
- **Adopted elements**: None.

## RW24: Wu et al., 2024 — PerturBench (ref 24)
- **DOI**: Not given in paper (arXiv:2408.10609)
- **Type**: bounds
- **Delta**:
  - What changed: Concurrent benchmark of ML models for cellular perturbation analysis; same direction of finding.
  - Why: Independent agreement.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW25: Li, L. et al., 2024 (ref 25)
- **DOI**: 10.1101/2024.12.23.630036 (bioRxiv preprint; the reference list also records 10.1126/sciadv.aed3414)
- **Type**: bounds
- **Delta**:
  - What changed: Concurrent systematic comparison of perturbation response prediction models; same direction of finding.
  - Why: Independent agreement.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW26: Li, C. et al., 2025 (ref 26)
- **DOI**: 10.1101/2024.12.20.629581 (bioRxiv preprint)
- **Type**: bounds
- **Delta**:
  - What changed: Concurrent benchmark of AI models for in silico gene perturbation; same direction of finding.
  - Why: Independent agreement.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW27: Wong, Hill & Moccia, 2025 (ref 27)
- **DOI**: 10.1093/bioinformatics/btaf317
- **Type**: bounds
- **Delta**:
  - What changed: Concurrent study: simple controls exceed the best deep learning algorithms for predicting genetic perturbations.
  - Why: Independent agreement.
- **Claims affected**: C01, C04
- **Adopted elements**: None.

## RW28: Gavriilidis et al., 2024 (ref 1)
- **DOI**: 10.1016/j.csbj.2024.04.058
- **Type**: bounds
- **Delta**:
  - What changed: Background review of perturbation modelling across single-cell omics; motivates the foundation-model framing.
  - Why: Background.
- **Claims affected**: none
- **Adopted elements**: None.

## RW29: Szałata et al., 2024 (ref 2)
- **DOI**: 10.1038/s41592-024-02353-z
- **Type**: bounds
- **Delta**:
  - What changed: Background review of transformers in single-cell omics.
  - Why: Background.
- **Claims affected**: none
- **Adopted elements**: None.

## RW30: Rood, Hupalowska & Regev, 2024 (ref 3)
- **DOI**: 10.1016/j.cell.2024.07.035
- **Type**: bounds
- **Delta**:
  - What changed: Background: proposal of a foundation model of causal cell biology with a perturbation atlas; this paper's finding that perturbation-data pretraining helps (C05) is consistent with that emphasis.
  - Why: Background.
- **Claims affected**: C05
- **Adopted elements**: None.

## RW31: Gayoso et al., 2022 — scvi-tools (ref 28)
- **DOI**: 10.1038/s41587-021-01206-w
- **Type**: bounds
- **Delta**:
  - What changed: Cited as an example where deep learning is effective in single-cell omics.
  - Why: Background (contrast with perturbation prediction).
- **Claims affected**: none
- **Adopted elements**: None.

## RW32: Luecken et al., 2022 (ref 29)
- **DOI**: 10.1038/s41592-021-01336-8
- **Type**: bounds
- **Delta**:
  - What changed: Cited as an example where deep learning is effective (atlas-level data integration benchmark).
  - Why: Background.
- **Claims affected**: none
- **Adopted elements**: None.

## RW33: Ahlmann-Eltze, 2025 — code and data of this benchmark (ref 33)
- **DOI**: 10.5281/zenodo.14832393
- **Type**: imports
- **Delta**:
  - What changed: Archive of this paper's code and intermediate results. The reporting summary gives a different Zenodo DOI (10.5281/zenodo.14833202); not resolved here.
  - Why: Reproducibility.
- **Claims affected**: all
- **Adopted elements**: Code and intermediate results.

## RW34: Ahlmann-Eltze & Huber, 2025 — LEMUR (ref 34)
- **DOI**: 10.1038/s41588-024-01996-0
- **Type**: extends
- **Delta**:
  - What changed: An anonymous reviewer of this earlier paper suggested comparing foundation models against simple linear models, which led to this work.
  - Why: Origin of the study (Acknowledgements).
- **Claims affected**: none
- **Adopted elements**: None stated.
