# Rigour review: Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines

**Tier: Sound** · **Mean score: 4.00 / 5** · Critical findings: 0 · Major findings: 1

A carefully scoped, well-traced ARA of a baseline-driven benchmark whose claims follow the Source Data even where the paper's text does not; its remaining weaknesses are mostly the paper's thin statistics on secondary analyses (cell-line transfer slopes, two single-perturbation splits) and one argued-not-tested claim (C09).

Produced by the ARA rigor-reviewer skill v3.1.0 (ARA Seal Level 2) on 2026-12-09. The review reads only the ARA and takes its reported evidence at face value; it does not re-run code or consult the paper. Each finding is tagged with its origin: **paper** (a limit of the published study that a faithful ARA inherits) or **compilation** (something the ARA itself could do better).

## Strengths

- Every number is traced to a figure-file line and Source Data sheet, and 18 paper-code or paper-data discrepancies are recorded and resolved in favour of the data (e.g. D18: 'mostly buffering' holds for only four of seven models).
- Claims carry explicit Conditions and untested boundaries, ARA interpretations are labelled, and single-dataset exceptions to 'consistently' are listed (C04, C07).
- The benchmark design itself is strong: task-appropriate simple baselines, random-embedding controls, fairness choices that favour the deep learning models, and a fully pinned, line-referenced code base.

## Weaknesses

- C06 rests on four linear-fit slopes with no uncertainty from one cell-line pair (paper), and the ARA did not compute the CIs its own criterion calls for.
- Single-perturbation statistics are thin: two splits, pooled bootstrap, 20 Adamson rows; tiny ratio differences are called 'interval-supported gains'.
- C09's distinctive 'may overstate' part is argued, not tested, yet marked supported with a hard-to-operationalise criterion; C01 contains an unlabelled interpretive clause.

## Dimension scores

| Dimension | Score | Main strength | Main weakness |
|---|---|---|---|
| D1 Evidence relevance | 4 | Every claim's Proof experiments substantively address the Statement, and the Evidence basis traces each number to a figure file line and Source Data sheet (e.g. C01 mean L2 2.766 vs 3.478-12.205 over 310 held-out predictions). | C09's 'may overstate deep learning performance' part has no experiment behind it: E01/E06 show the task-appropriate baselines are not beaten, but no published comparison is re-run (the ARA says this openly). |
| D2 Falsifiability | 4 | Most criteria are concrete and executable on public Source Data, with thresholds and the current values already reported (C03: 'more in all five splits, e.g. split 1: 52 vs 22'; C05: interval endpoints for every dataset; C08: per-split check of MOESM3). | C09's criterion ('rankings ... unchanged whether compared to CPA/no-change-type baselines or to the additive/mean/linear baselines') is hard to operationalise and does not address the 'may overstate' part of the claim. |
| D3 Scope calibration | 4 | Every claim has a Conditions field that names what was not tested (other cell types, CRISPR modalities, higher-order combinations, hyperparameter tuning, distributional metrics). | C01's Statement adds 'these models have not learned a combination rule that improves on additivity', which is neither sourced to the paper nor marked as ARA interpretation, and goes beyond what higher L2 error shows. |
| D4 Argument coherence | 4 | Clear arc: O1-O3 motivate G1 (no test against simple baselines), O1/O4/O5 motivate G2 (do representations carry information), O3 motivates G3 (interactions hidden in aggregate error); the Key Insight (simple baselines plus a linear decoder that accepts external embeddings) directly yields E01-E08. | C08 (compute cost) is not motivated by any observation or gap in problem.md; it appears as an add-on. |
| D5 Exploration integrity | 4 | Decisions carry real alternatives sourced from the peer review file (scVI, xTrimoGene, CINEMA-OT rejected with reasons; scFoundation zero-filling rejected because deficits could not be attributed; R^2 and E-distance rejected with reasons). | N06's failure_mode ('CPA performed worse than with the original code') is not quantified. |
| D6 Methodological rigour | 4 | Baselines are the point of the paper and are well chosen: no change and additive for doubles, the training mean and a low-rank LM for singles, plus random-embedding controls for the substitution experiment. | C06's slopes are reported without standard errors, intervals or tests; panel b has no Source Data and a wrong caption (D7). |

## Findings by severity

### Critical (0)

None.

### Major (1)

**F01** (D6 Methodological rigour; origin: paper; `logic/claims.md` · C06)

> the fitted slopes are small and the paper reports no significance test

- *Observation*: C06 is marked 'supported' on four linear-fit slopes (0.08, 0.04, -0.19, -0.15) from one cell-line pair, with no standard error, interval or test; panel b has no Source Data and its caption describes double perturbations that do not exist in this analysis (D7). The ARA recomputed the panel c slopes from MOESM11 but not their uncertainty, although its own falsification criterion is a 95% CI test that it says is runnable.
- *Why it matters*: A quantitative dependence claim without any uncertainty estimate cannot be distinguished from noise; with 203 finite points per direction, slopes of -0.19 and -0.15 on Pearson delta may or may not exclude zero. The Statement is carefully hedged, but the Status still asserts support.
- *Suggestion*: Compute the least-squares slope SEs and 95% CIs for panel c from MOESM11 and record them; if either CI includes 0, downgrade C06 to hypothesis or restrict it to the significant direction. Retitle C06 to name the K562/RPE1 pair and its correlational nature.

### Minor (11)

**F02** (D3 Scope calibration; origin: compilation; `logic/claims.md` · C01)

> these models have not learned a combination rule that improves on additivity

- *Observation*: C01's Statement ends with an interpretive clause that has no source quote and, unlike other claims, is not labelled 'ARA interpretation'.
- *Why it matters*: Higher L2 than the additive prediction may come from poor single-effect amplitudes (e.g. shrinkage toward control, C03) rather than a missing combination rule; E01 does not isolate the combination step.
- *Suggestion*: Label the clause as ARA interpretation or remove it; if kept, note that isolating it would require comparing each model's double prediction with the sum of its own single predictions.

**F03** (D2 Falsifiability; origin: compilation; `logic/claims.md` · C09)

> Rankings of deep learning models that are unchanged whether they are compared to CPA/no-change-type baselines or to the additive/mean/linear baselines (i.e. the models beat both).

- *Observation*: C09's falsification criterion is not executable as written and only addresses the tested part (simple baselines are not beaten), not the 'may overstate' part that distinguishes C09 from C01/C04. The Status is 'supported' although Conditions admits the distinctive part is argued, not tested.
- *Why it matters*: A claim whose main assertion cannot fail under its own criterion is effectively unfalsifiable; the 'supported' status then overstates its evidential standing.
- *Suggestion*: Either narrow C09 to the tested part, or give a concrete re-run test (e.g. re-run scGPT's published single-perturbation benchmark with a correctly specified LM and the Mean baseline and check whether scGPT's reported advantage persists), and consider Status 'hypothesis' for the overstatement part.

**F04** (D2 Falsifiability; origin: compilation; `logic/claims.md` · C04)

> A deep learning model whose mean L2 is lower, with a bootstrap 95% interval of the per-perturbation ratio to the mean baseline lying entirely below 1, on all three datasets.

- *Observation*: The Statement covers two baselines (training mean and low-rank LM) but the criterion only tests against the Mean baseline.
- *Why it matters*: A model that consistently beat the LM but not the Mean (or vice versa) is not covered, so the criterion is narrower than the claim.
- *Suggestion*: Add the parallel criterion with ratios to 'LM based on training', or state which baseline the claim is primarily about.

**F05** (D6 Methodological rigour; origin: paper; `logic/claims.md` · C04)

> On single datasets, small but interval-supported gains exist

- *Observation*: The single-perturbation benchmark has two splits; bootstrap intervals resample per-perturbation ratios pooled across splits, ignore split-level variance and are not corrected for 12 models x 3 datasets. Ratios such as scBERT* 0.999 (0.9986-0.9999) are called 'interval-supported gains'. Adamson has 20 rows, so its intervals are wide (GEARS 0.877-1.002).
- *Why it matters*: For a negative claim ('does not consistently beat'), low power makes non-significance weak evidence on Adamson, and calling sub-0.2% differences 'gains' over-reads pooled intervals. The headline C04 survives regardless (GEARS is clearly worse on RPE1, scGPT clearly worse everywhere), so this does not invalidate the claim.
- *Suggestion*: Report per-split means for Fig. 2a, describe the tiny ratio differences as negligible rather than gains, and note Adamson's low power next to the C04/C07 conclusions.

**F06** (D6 Methodological rigour; origin: paper; `logic/solution/constraints.md` · H04)

> Default parameters and tutorial code approximate each model's intended use; the original authors were invited to review the code (H04).

- *Observation*: No deep learning model was tuned; scFoundation ran 5 of its default 15 epochs because of the 3-day cap. Other choices favour some models (ground-truth input for UCE*/scBERT*, CPA early stopping on the 'test' half, D8).
- *Why it matters*: Biases run in both directions; the ARA lists them in different places (constraints, heuristics, D8), so a reader cannot easily judge their net effect on the negative result.
- *Suggestion*: Collect the threats to validity in one list in constraints.md with the direction of each bias (understates vs favours the deep learning models).

**F07** (D6 Methodological rigour; origin: paper; `logic/claims.md` · C05)

> so the embedding of a test perturbation is derived from the reference screen's measured response to the same target gene

- *Observation*: The best model in C05 uses, for each 'unseen' test perturbation, the measured response to the same target in another screen; the deep learning models and other LMs never receive this information, and Fig. 2c is restricted to perturbations present in the reference screen.
- *Why it matters*: The comparison measures the value of prior perturbation data, not of a better representation learned without it; the ARA states this clearly, so the risk is only that readers take 'consistently outperformed all other models' as a like-for-like comparison.
- *Suggestion*: Add one sentence to C05's Statement that the reference-P model has strictly more information about the test perturbations than the other models, and state how many perturbations were dropped by the reference-screen restriction.

**F08** (D3 Scope calibration; origin: compilation; `logic/solution/constraints.md` · C03)

> true for scGPT, UCE*, scBERT* (0.24–0.45)

- *Observation*: D4 and C03 accept the paper's 'LFC ~ 0' for scGPT, UCE* and scBERT* although the Source Data give mean predicted LFCs of 0.24-0.45 against observed 0.98-1.41 (extended_data_figure6.md).
- *Why it matters*: These predictions are small and nearly constant, which supports C03, but they are not ~0; endorsing the paper's wording slightly overstates the collapse.
- *Suggestion*: Describe them as 'small and nearly constant (SD <= 0.006)' with the values, and treat 'LFC ~ 0' as the paper's approximation.

**F09** (D6 Methodological rigour; origin: paper; `logic/solution/constraints.md` · D18)

> For these three models opposite predictions outnumber buffering ones, so the sentence holds for four of the seven deep learning models.

- *Observation*: The paper's main-text statement 'All models mostly predicted buffering interactions' contradicts its own Fig. 1f for scFoundation, Geneformer* and CPA; together with D1-D17 (counts in Fig. 2 captions, opacity rule, Extended Data Fig. 9 caption, GEARS embedding dimension), the paper has many reporting inconsistencies.
- *Why it matters*: None of these changes the headline conclusions, but they lower confidence in secondary statements taken from the paper's text. The ARA handles them well by following the data and recording each discrepancy.
- *Suggestion*: Keep the D-list; consider adding a one-line note in PAPER.md that secondary textual statements were checked against Source Data and which ones failed.

**F10** (D3 Scope calibration; origin: paper; `logic/claims.md` · C01)

> One dataset (Norman et al., K562, CRISPR activation, 100 single and 124 double perturbations)

- *Observation*: C01's title and the paper's headline speak of 'current fine-tuned deep learning models' in general, while the double-perturbation evidence is one CRISPRa dataset in one cell line with untuned models.
- *Why it matters*: The Conditions field bounds the claim correctly; the title alone reads more general than the evidence.
- *Suggestion*: Add 'on the Norman K562 CRISPRa data' to C01's title.

**F11** (D5 Exploration integrity; origin: compilation; `trace/exploration_tree.yaml` · N06)

> With the updated code, CPA performed worse than with the original code.

- *Observation*: The dead end's failure mode is not quantified, and some decision alternatives (N08's linear model for doubles, N02's unnamed other datasets) have no rationale for rejection.
- *Why it matters*: Unquantified failures and alternatives without reasons are less useful to someone deciding whether to revisit the branch.
- *Suggestion*: Add the CPA fix's effect size if the peer review file reports it, and one-line rejection reasons for N02 and N08 alternatives.

**F12** (D4 Argument coherence; origin: compilation; `logic/problem.md` · C08)

- *Observation*: No observation or gap in problem.md concerns compute cost, yet C08 and E09 are presented as a result.
- *Why it matters*: A claim with no motivating gap weakens the observation-gap-claim chain; the reader cannot tell what question C08 answers.
- *Suggestion*: Add an observation on the cost of fine-tuning (Extended Data Fig. 10, peer review Reviewer 2 point 5) and link C08 to it.

### Suggestion (2)

**F13** (D1 Evidence relevance; origin: compilation; `logic/claims.md` · C03)

> replace each model's predictions by their per-gene means across perturbations and recompute the top 100

- *Observation*: The proposed ablation is already partly available: the No change baseline is a constant prediction, and in Extended Data Fig. 5 it puts HBZ + HBG2 at 52 of 100 in split 1, the same as scGPT, UCE* and scBERT*.
- *Why it matters*: This existing data point directly supports the ARA's interpretation that near-constant predictions produce the HBG2/HBZ concentration.
- *Suggestion*: Cite the No change rows of Extended Data Fig. 5 in C03's Evidence basis as support for the interpretation.

**F14** (D1 Evidence relevance; origin: compilation; `logic/claims.md` · C05)

> **Proof**: [E07, E08]

- *Observation*: E08 analyses how transfer accuracy varies with cross-line expression difference; it does not compare embeddings, which is what C05 asserts.
- *Why it matters*: Listing it as proof suggests more independent support for C05 than exists; C05 rests on E07 alone.
- *Suggestion*: Remove E08 from C05's Proof, or state that it supports only the cross-cell-line caveat.

## Questions for the authors

- Do the Extended Data Fig. 9 slopes (0.08, 0.04, -0.19, -0.15) have 95% confidence intervals that exclude zero, and how many points does panel b contain?
- How much do the single-perturbation results vary between the two GEARS 'simulation' splits, and would a split-aware bootstrap change any of the Fig. 2c intervals?
- How many unseen perturbations were dropped from Fig. 2c because they were not measured in the reference Replogle screen, and do the other models' ratios change on the full Fig. 2a set?
- Would modest hyperparameter tuning (learning rate, epochs) of scGPT, GEARS or scFoundation (beyond five epochs) change the double-perturbation ranking against the additive baseline?
- How do the Methods counts of 73 / 398 / 629 valid perturbations relate to the 40 / 216 / 353 unique perturbations in the Fig. 2a Source Data?
- By how much did the CPA authors' proposed fix reduce CPA's performance?
