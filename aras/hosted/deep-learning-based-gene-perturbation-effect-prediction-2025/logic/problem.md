# Problem Specification

## Observations

### O1: Foundation models and dedicated deep learning models claim to predict perturbation effects
- **Statement**: Single-cell foundation models trained on transcriptomes of millions of cells (scGPT, scFoundation) and two dedicated deep learning models (GEARS, CPA) are presented as able to predict the transcriptome after genetic perturbations, including perturbations never seen in training. GEARS extrapolates via shared Gene Ontology annotations; the foundation models are "supposed to have learned the relationships between genes during pretraining to predict unseen perturbations".
- **Evidence**: Main text, p. 1657 and p. 1659: «claim to be able to predict gene expression changes caused by genetic perturbations»; «GEARS uses shared Gene Ontology12 annotations to extrapolate from the training data, whereas the foundation models are supposed to have learned the relationships between genes during pretraining to predict unseen perturbations.»
- **Implication**: These are testable predictive claims; they can be checked on held-out perturbations against baselines that encode no learned biology.

### O2: The published comparisons used baselines that may have been "easy"
- **Statement**: The papers presenting GEARS, scGPT and scFoundation compared against GEARS, CPA and a linear model. CPA was never designed to predict unseen perturbations, and the linear model in scGPT's benchmark "appears to have been set up such that it reverts to predicting no change over the control condition for any unseen perturbation".
- **Evidence**: Main text, p. 1660: «Some of these comparisons may have happened to be particularly ‘easy’.»; «The linear model used in scGPT’s benchmark appears to have been set up such that it reverts to predicting no change over the control condition for any unseen perturbation.»
- **Implication**: Reported advantages over such baselines do not show that the models beat a sensible simple predictor.

### O3: Double-perturbation expression is overwhelmingly additive
- **Statement**: In the Norman data (124 double perturbations × 1,000 most highly expressed read-out genes = 124,000 values), only 5,035 values deviate from the additive expectation at a false discovery rate of 5% (≈ 4.1%, computed by ARA as 5,035 / 124,000 = 0.0406). By class, 2.3% are buffering, 0.6% synergistic and none opposite.
- **Evidence**: Main text, p. 1657: «we identified 5,035 genetic interactions (out of potentially 124,000) at a false discovery rate of 5%»; Methods: «2.3% of the read-out gene expression values across all double perturbation were buffering interactions; 0.6% were synergistic; and zero were in the opposite direction of the individual perturbations.» Extended Data Fig. 3 (`evidence/figures/extended_data_figure3.md`), Fig. 1e (`evidence/figures/figure1.md`).
- **Implication**: A model that only adds single-perturbation effects is already right for most read-out values; a learned model must beat this to show it captures interactions.

### O4: Other benchmarks of foundation models found small benefits over simpler approaches
- **Statement**: Benchmarks of foundation models on other tasks (refs 17–19) found negligible benefit over simpler approaches, and two studies (refs 20, 21) found simple baselines outperform GEARS for unseen single or double perturbations.
- **Evidence**: Main text, p. 1660: «found negligible benefits compared to simpler approaches»; «simple baselines outperform GEARS for predicting unseen single or double perturbations»
- **Implication**: There is prior reason to doubt that large pretrained models beat simple predictors on perturbation tasks.

### O5: Pretraining data and benchmark data differ in cell type
- **Statement**: All benchmark datasets are cancer cell lines (K562, RPE1); Geneformer's authors excluded such lines from pretraining because of their high mutational burden.
- **Evidence**: Main text, p. 1660: «all datasets are from cancer cell lines, which, for example, Theodoris et al.5 excluded from their training data because of concerns about their high mutational burden.»
- **Implication**: Atlas pretraining may not transfer to these cells; the benchmark reflects the settings in which the models were originally showcased.

## Gaps

### G1: No test of perturbation-prediction claims against deliberately simple baselines
- **Statement**: It was not known whether foundation models and GEARS/CPA predict double or unseen single perturbation effects better than predictors that use no learned biology: no change, the sum of single effects, the training mean, or a low-rank linear model.
- **Caused by**: O1, O2, O3
- **Existing attempts**: The models' own publications (comparisons against GEARS, CPA and a linear model); concurrent preprints (refs 15, 16, 22–27).
- **Why they fail**: The baselines used could not address the task (CPA for unseen perturbations) or degenerated to no change (scGPT's linear model), so they set a low bar.

### G2: Unclear whether the models' pretrained representations carry usable perturbation knowledge
- **Statement**: Even if the end-to-end models underperform, their learned gene or perturbation embeddings might still contain useful information that their decoders fail to exploit.
- **Caused by**: O1, O4, O5
- **Existing attempts**: Not specified in paper beyond the models' own decoders.
- **Why they fail**: End-to-end evaluation confounds the quality of the representation with the quality of the decoder and fine-tuning.

### G3: Interaction prediction is not evaluated separately from overall error
- **Statement**: Low overall error does not show that a model predicts genetic interactions, because most double-perturbation values are additive (O3).
- **Caused by**: O3
- **Existing attempts**: Not specified in paper.
- **Why they fail**: Aggregate error metrics are dominated by additive read-outs.

## Key Insight
- **Insight**: Use deliberately simple, task-appropriate baselines as the bar — 'no change' and 'additive' for double perturbations, the training mean and a bilinear linear model Y ≈ G W Pᵀ + b for unseen single perturbations — and make the linear model accept externally supplied gene (G) or perturbation (P) embeddings. Then the same decoder can be used to test whether pretrained embeddings carry information, separately from the deep learning models' own decoders; and interactions can be scored as deviations from the additive expectation against an empirical null.
- **Derived from**: O2, O3, O4
- **Enables**: The double-perturbation benchmark (E01–E05), the single-perturbation benchmark (E06), the embedding-substitution test (E07) and the cell-line transfer analysis (E08).

## Assumptions
- A1: The phenotype of a perturbation is the mean log-normalised expression of its cells (pseudobulk); predictions are compared on the 1,000 genes most highly expressed in the control condition.
- A2: Running each model with its default parameters and tutorial code, with the original authors invited to review the code, approximates the model's intended performance. Methods: «We used each model, as much as possible, with their default parameters.»
- A3: Additivity of log fold changes is the null for "no genetic interaction", and the bulk of observed deviations from additivity follows a Normal null whose tails are interactions (Efron's empirical null, `locfdr`).
- A4: Random test–training partitions (five for double, two for single perturbations) are representative of the generalisation the models claim.
