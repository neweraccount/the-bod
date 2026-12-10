# Genetic interaction analysis

## Defining observed interactions (Methods; Extended Data Fig. 3)
1. For each of the 124 double perturbations and 1,000 read-out genes, compute $d = y^{AB} - (y^A + y^B - y^{\varnothing})$ (observed minus additive expectation). In the code: `mutate(error = AB - (A + B - ctrl))` (`notebooks/double_perturbation_analysis.Rmd:398`), on the split-1 ground truth restricted to the top-1,000 expressed genes (lines 403–405).
2. The differences form a mixture: a narrow peak at 0 (non-interactions) and two heavy tails (interactions).
3. Fit Efron's empirical null with `locfdr` 1.1-8: `set.seed(1)`; `locfdr::locfdr(filter_gt_df$error, nulltype = 1)` (lines 410–411).
4. Thresholds: for positive and negative deviations separately, the observed deviation whose local fdr is closest to 0.05 (lines 419–427). Values beyond the thresholds are interactions (5,035 of 124,000; Extended Data Fig. 3b counts 1,408 below and 3,627 above).
5. Classify interactions where both single LFCs share a sign as buffering (between 0 and the additive expectation), synergistic (beyond the additive expectation) or opposite (sign differs from the single effects); others as 'other'. Observed: 2.3% buffering, 0.6% synergistic, 0 opposite (Fig. 1e: 2,878 / 761 / 0, other 1,396).

## Scoring predicted interactions (Methods equations (4)–(6); Fig. 1c; Extended Data Fig. 4)
1. For each model, order all predictions (1,000 genes × 62 held-out doubles × 5 splits = 310,000) by $|\hat{Y} - \hat{Y}^{add}|$, largest first.
2. For each prefix length l, compute FDP (fraction of called pairs whose observed deviation is below the threshold u) and TPR (fraction of all true interactions recovered).
3. Plot sorted FDP against the running maximum of TPR (`mutate(tp = cummax(tp))`, line 732); curves are interpolated and averaged over splits (Source Data `MOESM3` Panel C has 101 FDP grid points per model).
4. Alternative views: PR and ROC curves with AUC mean ± s.e. over splits (Extended Data Fig. 4).
5. Class composition of the 500 largest predicted deviations per model (`slice_max(n = 500, order_by = abs(pred_minus_add), by = c(method))`, line 783), stratified by predicted class (Fig. 1f).

## Why the FDP–TPR curve
The paper prefers it to PR/ROC because it "provides a direct assessment of which fraction of interactions a model identifies for a fixed fraction of false positives" (Methods).
