# Constraints, assumptions and limitations

## Boundary conditions
- **Populations**: child, adolescent and young-adult cohorts (age ranges: ABCD 9–10.92, HBN 5.58–21.90, HCPD 8.08–21.92, PNC 8–21 years) in well-harmonised single-study datasets. The paper: «differences in populations and dataset quality could alter the effects of leakage» (p. 9).
- **Data**: resting-state functional connectomes from the Shen 268-node atlas (all four datasets); structural (DTI) connectomes in HCPD only (N = 635).
- **Phenotypes**: age (strong), matrix reasoning (moderate), attention problems (poor); the twin analysis adds four ABCD phenotypes. «the effects of leakage were tested in three phenotypes in this study, and do not comprehensively test across all effect sizes» (p. 9).
- **Models**: ridge regression (primary), SVR, CPM; random forest in the twin analysis only. Neural networks were not tested; the paper expects them to be «likely more susceptible to leakage» (p. 10).
- **Evaluation**: 5-fold cross-validation (20-fold in the twin script; D04), 100 seeds for full datasets; 10 resamples × 10 seeds for N = 100–400.
- **Metrics**: Pearson r (primary) and q² (secondary); MSE and MAE not reported.
- **Site correction**: within single studies whose acquisition is harmonised across sites; «we may underestimate the effects of site in other scenarios, such as when combining small datasets into one large study» (p. 11).

## Assumptions
- One modification at a time: each leaky pipeline is designed to differ from the gold standard in one step (Fig. 1). Exceptions in the code: leaky feature selection also selects on covariate-unadjusted features (D17), and subject leakage also splits by row, ignoring family structure in ABCD and HCPD (`run_leakage.py:200-202`); see assumption A2 in `logic/problem.md`.
- The gold standard is itself non-leaky. The paper acknowledges covariate regression «itself may lead to leakage» (p. 8).
- Exact duplicate scans stand in for repeated measures; «subject leakage is not directly comparable to longitudinal or repeated measurements studies» (p. 12).
- Differences in scan length between datasets may change performance but «should not affect the main conclusions of this paper regarding leakage» (p. 10).

## Leakage forms not studied (paper, Methods p. 11)
- Temporal leakage (not relevant to cross-sectional static connectivity).
- Hyperparameter selection in the combined training/test data (studied previously, ref. 49).
- Unsupervised dimensionality reduction (e.g. ICA) on combined data.
- Standardisation (z-scoring) of the phenotype outside folds (dropped because r and q² are insensitive to it; see C12, E10).
- Illegitimate features.

## Known limitations (paper)
- «this study cannot possibly cover all forms of leakage for all datasets and phenotypes» (p. 9).
- Little-to-no effect of a leakage form here «does not mean that leakage is acceptable in any case» (p. 9).
- Leakage is not always well-defined; e.g. leave-one-site-out is required only if the model must generalise to new sites (p. 10).
- Alternatives to covariate regression and site correction (covariate-only baseline models, leave-one-site-out) may be more appropriate in some settings (p. 10).

## Known limitations (ARA observations from the code and data)
- The committed `run_leakage.py` cannot run as-is (line 135 SyntaxError; D11), and the imaging data cannot be shared, so the main results cannot be reproduced from the repository alone. The Source Data workbook allows re-plotting and checking summary statistics.
- The family-percentage simulation selects participants deterministically, so the 100 seeds vary only the folds, not the sampled families (D12).
- See `evidence/results/discrepancies.md` for all 25 recorded paper–code–data discrepancies.
