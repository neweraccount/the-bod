# Rigour review: Next generation reservoir computing

**Tier: Adequate** (mean score 3.67 / 5)

A carefully scoped, code-audited ARA of a paper whose comparative and design-rationale claims were never tested head to head or by ablation. The compilation separates what was shown from what was argued, so the remaining weaknesses are mostly the paper's.

Produced by the ARA rigor-reviewer skill v3.1.0 (ARA Seal Level 2) on 2026-12-09. Tree hash reviewed: `49303ee574237db63a7fc3312cb5fb6d94e68df85ab38e8fdc560cc5506b5403`.

## Strengths
- Claims are scoped to what was run. Claims that a configuration worked (C01, C07, C09, C11) are kept apart from untested causal readings (C12–C14, recorded as hypotheses). C10 is downgraded to a hypothesis because the pinned code compares the forecast with a noise-driven trajectory, not a noise-free one (D04).
- Falsification criteria are numeric and tied to named scripts at a pinned commit, so most claims can be re-tested independently.
- The ARA audits 16 paper–code and internal discrepancies and recomputes the speed-up table itself, which makes the evidence chain transparent.

## Weaknesses
- No traditional RC is run on the same data. All accuracy, warm-up, data and cost comparisons rely on literature values or an operation count (paper).
- There are no ablations of k, s, polynomial order, the increment target or the feature-set symmetry. Uncertainties come from correlated segments of one trajectory (paper).
- The exploration tree has no negative results, and the "few metaparameters" benefit that motivates gap G1 is argued rather than tested (paper).

## Dimension scores
| Dimension | Score |
|---|---|
| D1 Evidence relevance | 4 |
| D2 Falsifiability quality | 4 |
| D3 Scope calibration | 4 |
| D4 Argument coherence | 4 |
| D5 Exploration integrity | 3 |
| D6 Methodological rigour | 3 |
| **Mean** | **3.67** |

## Findings

Origin says whether the weakness is inherited from the paper or introduced by the compilation.

### Critical
None.

### Major
- **F01 (D6, paper) — no same-data baseline.** `logic/experiments.md:29` (E01): "None run in the paper; compared in prose with optimized traditional RCs from refs 3, 12, 14." No experiment trains a traditional RC on the same data. The comparisons behind C01 (comparable accuracy), C05 (warm-up) and C06 (cost) use literature values and an operation-count model. The ARA scopes these claims correctly, but the paper's central comparative conclusion remains unmeasured. *Suggestion:* add a "proposed, not run" matched-data comparison entry. The C01, C05 and C06 falsification criteria already specify it.

### Minor
- **F02 (D6, paper) — no ablations.** `logic/solution/constraints.md:206`. No experiment varies k, s, polynomial order, the increment target, the constant term or the odd-only feature set. The ARA contains the damage by recording C12–C14 as hypotheses. *Suggestion:* list the specific ablations as open tests under N18.
- **F03 (D6, paper) — correlated uncertainty estimates.** `data/dataset.md:15`. All segments come from one trajectory. The inference segments start 20 time units apart but test over 45, so their test windows overlap. The noise test uses one realisation. *Suggestion:* note that the overlap makes E03's standard error optimistic.
- **F04 (D1, paper) — C08 rests on collinear weights.** `logic/claims.md:125`. Large "off-vector-field" weights such as x(t−dt) ≈ −0.84 nearly cancel x(t) ≈ +0.76 on almost identical features. Under weak regularisation, individual weights are poorly identified. *Suggestion:* add a caveat and use a basis-independent test, such as comparing the learned increment with dt·f(X).
- **F05 (D4, compilation) — α-sensitivity restated without caveat.** `logic/solution/heuristics.md:30` and `src/configs/hyperparameters.md:32` state that small training sets are more α-sensitive. C03 excludes this result as not shown. *Suggestion:* add "stated, not shown" in both places.
- **F06 (D4, paper) — metaparameter half of G1 untested.** `logic/problem.md:53`. No claim shows the NG-RC's k, s, dt, p and α are easy to set. α spans 2.5×10⁻⁶ to 5×10⁻², and the double-scroll α is not reported. *Suggestion:* mark the benefit as argued, and add it to the open questions.
- **F07 (D5, paper) — no negative results in the tree.** `trace/exploration_tree.yaml:4`. The tree has no dead ends or pivots, and its alternatives were never evaluated. The tree says so honestly. *Suggestion:* add the unrun counterfactuals as open-test leaves.
- **F08 (D2, compilation) — loose or definitional criteria.** `logic/claims.md:175` (C11 fails only at a 5× ratio; 1.9× was observed). Also `:81` (C05's first half) and `:112` (C07's zero steady state), which hold by construction. *Suggestion:* tighten C11, and label the definitional halves as consistency checks.
- **F09 (D3, compilation) — C01 heading over-generalises.** `logic/claims.md:10`. The heading says "low-dimensional chaotic flows", but the evidence covers two 3-variable systems. The Conditions field and the PAPER.md summary are scoped correctly. *Suggestion:* name the two systems in the title.
- **F10 (D6, paper) — climate reproduction mostly qualitative.** `logic/claims.md:31`. The attractor and return-map comparisons are visual. The only quantitative measure is the USS distances, and no Lyapunov exponents or invariant measures are reported. *Suggestion:* add a quantitative climate test to the open questions.

### Suggestions
- **F11 (D1, compilation).** C04's Proof lists E06, which supplies parameter counts but no data-requirement measurement (`logic/claims.md`, C04). Remove it or annotate it.

## Questions for the authors
1. How was the double-scroll ridge parameter (1×10⁻³ in the code) chosen, and how sensitive is Fig. 3 to it?
2. How does the inference error change with s = 1 instead of s = 5?
3. What is the SI Note 5 error against the truly noise-free trajectory, with the constant feature kept during forecasting?
4. How were the upper ends of the ref. 12 speed-up ranges (163; 41) obtained, given that the stated formula gives about 35 and 7?
5. Does the near-cancelling x(t)/x(t−dt) weight pattern in W_out persist under stronger regularisation?
