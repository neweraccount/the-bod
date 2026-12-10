# Concepts

## Data leakage
- **Notation**: —
- **Definition**: Information about the test data being introduced into the model during training, which breaks the separation between training and test data that cross-validation relies on. The paper: «Data leakage is when information about the test data is introduced into the model during training16, nullifying the benefits of separating training and test data.» (p. 1)
- **Boundary conditions**: Some cases are universally leakage (ignoring family structure, duplicated data, feature selection on combined data); in others it depends on the goal, e.g. leave-one-site-out is needed only if the model must generalise to new sites (Discussion, p. 10).
- **Related concepts**: Gold standard pipeline, Feature leakage, Subject leakage, Family leakage

## Gold standard pipeline
- **Notation**: r_gold, q²_gold
- **Definition**: The paper's non-leaky reference: ridge regression in 5-fold cross-validation, data split by family where available (ABCD, HCPD), covariates regressed within folds, site corrected with ComBat within folds (ABCD, HBN, HCPD), top 5% of features selected within folds, L2 penalty chosen by nested grid search.
- **Boundary conditions**: Covariate regression and site correction are included because they are common; the paper notes alternatives (covariate-only baseline models, leave-one-site-out) may be more appropriate in some applications (p. 9).
- **Related concepts**: Data leakage, Non-leaky analysis choices

## Non-leaky analysis choices
- **Notation**: —
- **Definition**: Variants of the gold standard that omit covariate regression, omit site correction, or omit both. They are not leakage but alternative, legitimate analysis decisions; the paper reports them to show that analysis choices alone change results.
- **Boundary conditions**: Not specified in paper.
- **Related concepts**: Gold standard pipeline, Covariate regression

## Feature leakage (leaky feature selection)
- **Notation**: —
- **Definition**: Selecting features using the combined training and test data, e.g. the top 5% of edges most correlated with the phenotype in the entire dataset, and then evaluating with cross-validation. Corresponds to Kapoor & Narayanan's «feature selection jointly on the training and test sets» (Supplementary Table 1).
- **Boundary conditions**: Can occur in subtle ways, e.g. picking networks that differ between groups in the whole dataset and then using them as predictors (p. 7, p. 11). In the code the leaky selection is made on covariate-unadjusted features (discrepancies D17).
- **Related concepts**: Data leakage, Connectome-based predictive modeling

## Leaky site correction
- **Notation**: x^adjusted_{i,j,v} = (x_{i,j,v} − α̂_v − γ*_{i,v}) / δ*_{i,v} + α̂_v (Eq. 1)
- **Definition**: Estimating ComBat's overall mean α_v, additive site effect γ_{i,v} and multiplicative site effect δ_{i,v} on the combined training and test data, instead of estimating them in the training fold and applying them to the test fold.
- **Boundary conditions**: Studied only within single datasets with harmonised acquisition; the paper expects larger effects when combining datasets or when site is confounded with group (pp. 9, 11). PNC has no site field.
- **Related concepts**: ComBat, Leaky covariate regression

## ComBat
- **Notation**: α_v, γ_{i,v}, δ_{i,v}
- **Definition**: An empirical-Bayes batch-effect correction (Johnson et al. 2007; Fortin et al. 2017, 2018) used to remove site effects from each feature. The paper applies it separately from covariate regression «because ComBat is designed for batch effects, not continuous variables» (p. 11). Implemented with `neuroCombat` / `neuroCombatFromTraining`.
- **Boundary conditions**: Needs more than one participant per site after resampling, which is why the sample-size analysis draws ABCD only from its four largest sites (p. 12).
- **Related concepts**: Leaky site correction

## Covariate regression
- **Notation**: β̂_train = (C_trainᵀ C_train)⁻¹ C_trainᵀ X_train; X_train,adj = X_train − C_train β̂_train; X_test,adj = X_test − C_test β̂_train (Eqs. 4–6)
- **Definition**: Removing the linear effect of covariates (mean frame-wise displacement, sex, and age unless age is predicted) from every connectivity feature, with OLS coefficients estimated in the training fold and applied to the test fold.
- **Boundary conditions**: The paper writes C as [N × (k + 1)] «which includes an intercept term»; the code adds no intercept column (discrepancies D09). Covariate regression itself may introduce leakage (ref. 41, Hamdan et al.).
- **Related concepts**: Leaky covariate regression, Non-leaky analysis choices

## Leaky covariate regression
- **Notation**: β̂ = (CᵀC)⁻¹CᵀX; X_adjusted = X − Cβ̂ (Eqs. 2–3)
- **Definition**: Estimating the covariate-regression coefficients on the combined training and test data (Eqs. 2–3) instead of within folds. In this study it lowered performance.
- **Boundary conditions**: Covariates were mean FD, sex and age; other covariate sets untested.
- **Related concepts**: Covariate regression, Data leakage

## Family leakage
- **Notation**: —
- **Definition**: Having one family member in the training set and another in the test set; avoided by splitting cross-validation folds by family. Example from the paper: with 1000 participants from 500 families, 5-fold cross-validation should train on 400 randomly selected families and test on the other 100 (p. 12).
- **Boundary conditions**: Only applicable where family IDs exist (ABCD, HCPD). Called "twin leakage" in the ABCD twin-only analysis.
- **Related concepts**: Subject leakage, MAE ratio

## Subject leakage
- **Notation**: —
- **Definition**: Treating repeated data from the same participant as separate samples. The paper simulates an extreme version by appending exact duplicates of a random 5%, 10% or 20% of participants before cross-validation (e.g. 20% of 1000 participants adds 200 repeats, giving 1200 rows), with splits made at the row level.
- **Boundary conditions**: Exact duplicates are «not directly comparable to longitudinal or repeated measurements studies» (p. 12); family structure is not accounted for in these splits.
- **Related concepts**: Family leakage, Data leakage

## q² (cross-validation R²)
- **Notation**: q² = 1 − Σ(y − y_pred)² / Σ(y − ȳ)² (Eq. 7)
- **Definition**: The coefficient of determination computed on predictions concatenated across test folds; the paper's secondary metric.
- **Boundary conditions**: Can be negative when predictions have a larger mean squared error than predicting the mean, as for attention problems (p. 2, p. 12). Insensitive, like r, to standardising the target on pooled data (C12).
- **Related concepts**: Pearson r (performance), Δr / Δq²

## Pearson r (performance metric)
- **Notation**: r
- **Definition**: The correlation between observed and predicted phenotype, computed on predictions concatenated across the five test folds; the paper's main metric, also used as the inner grid-search score.
- **Boundary conditions**: «does not necessarily reflect predictive power but is commonly used to establish brain-behavior relationships» (p. 12).
- **Related concepts**: q² (cross-validation R²)

## Δr / Δq² (leakage effect)
- **Notation**: Δr = r_leaky − r_gold
- **Definition**: The difference in performance between a leaky (or alternative) pipeline and the gold standard. For full datasets the paper reports differences of medians over 100 seeds; for the sample-size analysis, per-evaluation differences for one seed of 5-fold cross-validation (Fig. 9) or differences of medians over 10 seeds (Supp. Fig. 9).
- **Boundary conditions**: Single-run Δr at small N can be large in either direction by chance (C07).
- **Related concepts**: Gold standard pipeline

## Connectome-based predictive modeling (CPM)
- **Notation**: —
- **Definition**: A model that, after selecting features, sums the positively associated selected edges and subtracts the negatively associated ones into one score per participant and fits a univariate linear regression (ref. 2, Shen et al. 2017; code `run_leakage.py:290-305`).
- **Boundary conditions**: Here combined positive and negative networks into a single number, with the same 5% feature selection as the other models.
- **Related concepts**: Feature leakage

## Coefficient similarity (r_coef)
- **Notation**: r_coef
- **Definition**: The correlation between a pipeline's ridge coefficients (averaged over the five folds of a seed) and the gold-standard coefficients; used to assess changes in model interpretation (Fig. 8, Supp. Fig. 7).
- **Boundary conditions**: Ridge only. Leaky feature selection uses one fixed feature subset while the gold standard selects a different subset in each fold, which by itself lowers r_coef (p. 9).
- **Related concepts**: Subnetwork rank correlation

## Subnetwork rank correlation (r_spearman,network)
- **Notation**: r_spearman,network (r_rank,network in Supp. Fig. 8)
- **Definition**: The Spearman correlation between pipelines in the number of selected edges in each of the 55 subnetworks (pairs of 10 canonical networks), adjusted for subnetwork size.
- **Boundary conditions**: Not specified in paper.
- **Related concepts**: Coefficient similarity (r_coef)

## MAE ratio (twin phenotype similarity)
- **Notation**: MAE Ratio = MAE(y_p, y_p,twin) / MAE(y_p, y_p,non-twin)
- **Definition**: For each participant, the mean absolute difference in phenotype from their twin divided by that from all non-twin participants, averaged over participants; values near 0 mean twins are very similar (SI §S3).
- **Boundary conditions**: Chosen instead of literature heritability because e.g. age is identical between twins without being "heritable", and CBCL scores are parent-reported (SI p. 3).
- **Related concepts**: Family leakage
