# Concepts

## Additive expectation (additive model)
- **Notation**: $\hat{y}^{add} = y^{A} + y^{B} - y^{\varnothing}$
- **Definition**: The predicted expression after the double perturbation of genes A and B, obtained by adding the two single-perturbation log fold changes to the control profile; $y^A$ and $y^B$ are the mean observed expression vectors of the single perturbations and $y^{\varnothing}$ the control (Methods, equation (2)). Used both as a baseline predictor and as the reference against which genetic interactions are defined.
- **Boundary conditions**: Needs both single perturbations to have been measured; it cannot predict any interaction by construction. The paper notes it is a special case of the linear model with $G = Y_{single}$, binary P, $W = I$ and $b = -y^{\varnothing}$.
- **Related concepts**: Genetic interaction, No-change baseline, Bilinear linear model

## No-change baseline
- **Notation**: $\hat{y} = y^{\varnothing}$
- **Definition**: A predictor that, for every perturbation, returns the expression of the control (unperturbed) condition.
- **Boundary conditions**: Its Pearson delta is undefined (all predicted changes are zero). For interaction calling, it predicts every read-out's deviation from additivity as $y^{\varnothing} - \hat{y}^{add}$, i.e. the negative of the summed single effects, so it can never predict synergistic or opposite deviations (Main text: «The ‘no change’ baseline cannot, by definition, find synergistic interactions»).
- **Related concepts**: Additive expectation, Mean baseline, Interaction classes

## Mean baseline
- **Notation**: $b = \frac{1}{N}\sum_i Y^{train}_{:i}$
- **Definition**: A predictor that returns, for every unseen perturbation, the mean expression profile across all perturbations in the training set (pseudobulk means). Adopted from the preprints of Kernfeld et al. and Csendes et al. during revision.
- **Boundary conditions**: Ignores the identity of the perturbation; used for the single-perturbation benchmark. In the code it is the row mean of the training pseudobulks (`benchmark/src/run_mean_prediction.R:54`).
- **Related concepts**: Bilinear linear model, No-change baseline

## Bilinear linear model (LM)
- **Notation**: $\operatorname{argmin}_W \lVert Y_{train} - (G W P^{T} + b)\rVert_2^2$; $W = (G^TG + \lambda I)^{-1} G^T (Y_{train} - b) P (P^TP + \lambda I)^{-1}$; $\hat{Y} = G W \tilde{P}^T + b$
- **Definition**: Each read-out gene is represented by a K-dimensional row of G and each perturbation by an L-dimensional row of P; the K × L matrix W is fitted by ridge-regularised normal equations (λ = 0.1) on the training pseudobulk matrix Y (genes × perturbations) after subtracting the row means b. By default G holds the top K = 10 principal components of $Y_{train}$ and P is the subset of rows of G for the perturbed genes; $\tilde{P}$ holds the rows of G for genes perturbed in the test data.
- **Boundary conditions**: With P taken from G, it can only predict perturbations whose target gene is among the read-out genes. G or P can be replaced by any external embedding (scGPT or scFoundation gene embeddings, GEARS GO embedding, PCA of a reference screen's perturbation means, which is another cell line for the two Replogle datasets and Replogle K562 for the K562 Adamson data; or random matrices).
- **Related concepts**: Mean baseline, Additive expectation, Linear decoder, Pseudobulk

## Linear decoder
- **Notation**: —
- **Definition**: For foundation models without a built-in expression output (Geneformer, UCE, scBERT), a ridge regression fitted to predict the gene expression of perturbed training cells from their (in silico) perturbed embeddings, then applied to the test embeddings and averaged per perturbation. In the code: `Ridge(fit_intercept = True)` (e.g. `benchmark/src/run_geneformer.py:283`).
- **Boundary conditions**: Results for models using it are marked with an asterisk. UCE and scBERT have no in silico perturbation function; their perturbed input overwrites the perturbed genes with ground-truth values, which can leak test information.
- **Related concepts**: Bilinear linear model

## L2 prediction error
- **Notation**: $L_2(\hat{y}, y) = \sqrt{\sum_g (\hat{y}_g - y_g)^2}$
- **Definition**: Euclidean distance between the predicted and observed (pseudobulk) expression vectors over the read-out genes, by default the 1,000 genes most highly expressed in the control condition. The Methods also call it "root mean squared error", although the formula has no division by the number of genes.
- **Boundary conditions**: Penalises errors of amplitude; dominated by genes with large changes. The dependence on the number of read-out genes is shown in Extended Data Figs. 2b and 8b.
- **Related concepts**: Pearson delta

## Pearson delta
- **Notation**: $\mathrm{PearsonDelta}(\hat{y}, y) = \mathrm{cor}(\hat{y} - y^{\varnothing}, y - y^{\varnothing})$
- **Definition**: The Pearson correlation between predicted and observed changes relative to the control, as suggested by Cui et al. (scGPT).
- **Boundary conditions**: Does not penalise predictions that are consistently too small or too large in amplitude; emphasises the direction of change. Undefined for the no-change predictor.
- **Related concepts**: L2 prediction error

## Genetic interaction (empirical-null definition)
- **Notation**: $d = y^{AB} - \hat{y}^{add}$; interaction if $d$ lies beyond the thresholds where the local fdr of Efron's empirical null is 5%
- **Definition**: A double perturbation is said to interact on a read-out gene if the observed expression differs from the additive expectation by more than expected under a Normal null model fitted to the mixture of differences (a narrow central peak of non-interactions and two heavy tails) with the `locfdr` package (version 1.1-8, `nulltype = 1`).
- **Boundary conditions**: Fitted on the 124 double perturbations × 1,000 read-out genes of the full dataset (split 1). Interactions are defined on pseudobulk log expression, not on single cells.
- **Related concepts**: Additive expectation, Interaction classes, TPR–FDP curve

## Interaction classes
- **Notation**: buffering, synergistic, opposite, other
- **Definition**: For an interaction where the two single LFCs have the same sign: 'buffering' if the double LFC lies between 0 and the additive expectation; 'synergistic' if it exceeds the additive expectation; 'opposite' if its sign differs from the single effects. If the single effects point in opposite directions: 'other'.
- **Boundary conditions**: Applied identically to observed and predicted deviations (Fig. 1d, 1f). In the Norman data 2.3% of values are buffering, 0.6% synergistic and none opposite.
- **Related concepts**: Genetic interaction, No-change baseline

## TPR–FDP curve
- **Notation**: $FDP_l = \frac{1}{l}\sum_{i=1}^{l}\mathbf{1}(|Y - \hat{Y}^{add}|_{j_i} < u)$, $TPR_l = \frac{\sum_{i=1}^{l}\mathbf{1}(|Y - \hat{Y}^{add}|_{j_i} \ge u)}{\sum_{i=1}^{N}\mathbf{1}(|Y - \hat{Y}^{add}|_{i} \ge u)}$, with $j = \operatorname{argsort}(|\hat{Y} - \hat{Y}^{add}|)$ (largest predicted deviation first)
- **Definition**: Ranks all gene × perturbation predictions by how far the model's prediction deviates from the additive expectation and traces, for each cutoff, the fraction of true interactions recovered (TPR) against the fraction of called interactions that are not true interactions (false discovery proportion), plotting the running maximum TPR against sorted FDP.
- **Boundary conditions**: The paper prefers it to PR and ROC curves because it gives the fraction of interactions found for a fixed fraction of false positives; the additive model has no curve because it predicts no deviations.
- **Related concepts**: Genetic interaction, Interaction classes

## Pseudobulk
- **Notation**: —
- **Definition**: The per-condition mean of log-normalised single-cell expression (one column per perturbation), used as the data matrix $Y_{train}$ and as the observed phenotype. In the code computed with `glmGamPoi::pseudobulk` (`benchmark/src/run_linear_pretrained_model.R:87`).
- **Boundary conditions**: Averages away cell-to-cell heterogeneity; the benchmark evaluates mean responses only.
- **Related concepts**: Bilinear linear model, L2 prediction error
