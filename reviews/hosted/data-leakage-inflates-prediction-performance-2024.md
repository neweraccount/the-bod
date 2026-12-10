# Rigour review: Data leakage inflates prediction performance in connectome-based machine learning models

**Tier: Sound** · **Mean score: 4.17 / 5** · No critical findings

This review was produced by the ARA rigor-reviewer skill v3.1.0 (ARA Seal Level 2) on 2026-12-09. It reviews the ARA only and takes its reported evidence at face value. Each finding is labelled with its origin: **paper** (a limitation inherited from the paper's design or reporting) or **compilation** (how the ARA states or scopes it).

## Summary

This is a carefully hedged ARA of a controlled leakage benchmark, and its values are checked against the paper's Source Data. The main claims are well supported: feature and subject leakage inflate performance, pooled covariate regression deflates it, and site and family leakage are near-null in harmonised single studies. The weakest parts are the family-share trend in C05, which is confounded with sample size and fold count, and the coefficient-change claim in C08, which lacks a seed-to-seed noise floor.

## Strengths

- Every quantitative claim is tied to a quoted paper sentence and to a Source Data value recomputed by the ARA. Twenty-five paper/code/data discrepancies are recorded, and each claim they affect points to them instead of silently resolving them.
- Claims are tightly scoped. Their conditions state the regime (harmonised single-study sites, exact duplicates as a proxy for repeated scans, three phenotypes, coefficients for ridge only), list exceptions cell by cell, and keep the ARA's interpretation separate from the paper's statements.
- Almost all falsification criteria are quantitative and can be run on the stated pipeline (cell counts, thresholds, Spearman bounds, a matched-count SD test). Several have already been checked against the Source Data.
- The exploration tree records a real dead end (leaky z-scoring, which r and q² cannot detect) and two real pivots (an expanded family-leakage analysis after review, and a corrected ABCD dataset). These are carried through consistently to the experiments, the claims and the discrepancy log.

## Weaknesses

- **C05** attributes the family-leakage trend to the share of related participants. In the simulation, however, the total N falls as that share rises. The twin subset also differs from the full sample in N and in the number of outer folds (20 vs 5).
- **C08** says leakage changes learned weights "even when its effect on performance is small". This rests on r_coef values of about 0.74–0.94 for family and subject leakage, with no gold-vs-gold reference (different seed or split). Variation caused by different splits therefore cannot be separated from the effect of leakage.
- Leakage effects are differences of medians over CV seeds. They come with no uncertainty from resampling participants and no statistical tests. This is the paper's design and the ARA discloses it, but it weakens the small-effect claims (C04, C05, and the ABCD cells of C06 and C09).

## Dimension scores

| Dimension | Score | Key point |
|---|---|---|
| D1 Evidence relevance | 4 | Proof experiments address each claim, and the causal claims use a single-modification design against a paired gold standard. The C05 trend and the small-effect part of C08 have weaker support. |
| D2 Falsifiability | 4 | Specific, numeric and executable criteria. C10's criterion does not test the ordering it claims. Some thresholds were set after seeing the data. |
| D3 Scope calibration | 4 | Hedging is excellent and assumptions are explicit. The C05 confound is unstated. C09's within-ABCD comparison is presented as a single-factor change. C07 says "both directions" too broadly. |
| D4 Argument coherence | 5 | Clear chain from observations to gaps, insight, design, claims and evidence. Every gap is covered, and paper-vs-data conflicts are reported, not resolved. |
| D5 Exploration integrity | 4 | A specific dead end, real reviewer-driven pivots, and decisions with real alternatives. No nodes for the selection rate, the outer-fold count or the primary model. |
| D6 Methodological rigour | 4 | Paired gold-standard baselines and broad robustness checks. No noise floor for the coefficients, no sampling uncertainty for small effects, and the simulation uses one fixed subsample. |

## Findings

### Critical
None.

### Major
- **F01 (D6, C08, origin: paper)** — `logic/claims.md:133`. The claim that leakage changes weights "even when its effect on performance is small" rests on family-leakage r_coef values of 0.79–0.94. No gold-vs-gold r_coef across seeds is reported. Family and subject leakage change the fold assignment, so part of the drop may reflect split variation rather than leaked information. *Suggestion:* state the missing noise floor in C08 and restrict the small-effect clause, or list it as a question for the authors.
- **F02 (D3, C05, origin: paper)** — `logic/claims.md:74`. In the family-percentage simulation, N falls as the share of multi-member families rises. The ARA notes this in `supp_figure4.md:27` but does not treat it as a confound. The twin-subset comparison also changes N and the fold count (20 vs 5). *Suggestion:* state both confounds in the Conditions and cite the near-zero family-leakage results at N = 100–400 (Fig. 9 Source Data) as partial evidence against an N-only explanation. Soften "tends to grow as the share … rises" to an association.

### Minor
- **F03 (D3, C09, origin: compilation)** — `logic/claims.md:148`. The within-ABCD subsample comparison is called the stronger evidence for sample size. The subsamples, however, also differ in site set, inner-CV folds (5 vs 2), single-run vs median reporting, and the D17 selection-on-unadjusted-features difference, which assumption A2 links only to C01 and C08.
- **F04 (D3, C07, origin: compilation)** — `logic/claims.md:115`. "In both directions" is applied to "a given leak", but single-run Δr for feature leakage stays positive at every N. The title's "does not remove it" also refers to something different from what the falsification's "does not remove" tests.
- **F05 (D2, C10, origin: compilation)** — `logic/claims.md:173`. The criterion tests only the sign of two leaks, not the ordering of leakage types that the claim asserts. "Range exceeds" is ambiguous.
- **F06 (D6, E01, origin: paper)** — `logic/solution/study_design.md:33`. No tests or sampling-uncertainty estimates are given for leakage effects. This does not matter for the large effects, but it does for the small effects that support C04, C05 and C09.
- **F07 (D6, E04, origin: paper)** — `logic/experiments.md:87`. The simulation uses one fixed singleton subsample per fraction (D12). Its percentile bands and trend check therefore reflect only variation across folds.
- **F08 (D5, N04, origin: paper)** — `trace/exploration_tree.yaml:43`. There are no decision nodes for the 5% selection rate, 5-fold outer CV, or ridge as the primary model. C01 notes that other selection rates are untested.

### Suggestions
- **F09 (D2, C05, origin: compilation)** — `logic/claims.md:89`. Some thresholds were set with the Source Data in view and lie well inside the observed values (C05 requires 22/28 and 28/28 were observed; C04's limit is |Δr| ≥ 0.05 while the observed maximum is 0.013; C06's limit is −0.5 while −0.685 and −0.699 were observed). Say that they are meant for replication on new data.
- **F10 (D2, C12, origin: compilation)** — `logic/claims.md:205`. The falsification criterion only re-checks existing Source Data rows. Add a test on fresh data using MSE or MAE.

## Questions for the authors
1. What is the gold-vs-gold r_coef across CV seeds in each dataset × phenotype cell?
2. Was the family-share simulation run at a fixed N, to separate the share of relatives from sample size?
3. Was the twin analysis run with 20 or with 5 outer folds, and how would twin leakage change with 5?
4. How sensitive is feature-leakage inflation to the selection rate, and to whether leaky selection is done before or after covariate regression?
5. Can sampling uncertainty be given for the small effects (site, family, twin, and ABCD feature leakage)?
