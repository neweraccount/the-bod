# Claims

Source conventions: paper quotes are verbatim from `fulltext.xml` (JATS), located by `paper.pdf` page and section; SI quotes are from the Supplementary Information PDF (MOESM1); Peer Review File quotes are from MOESM2. `SDC:<line>` = `evidence/results/source_data_check.md` line (ARA-computed from the paper's Source Data, per-seed performance values only); repo paths are at commit `0980c685342131b34958c3f00cdc3f6512de84ac`. Where the paper's text and its Source Data disagree, the paper's sentence is quoted as the paper's and the conflict is pointed to in `evidence/results/discrepancies.md` (D##), without deciding between them. Text marked *ARA interpretation* is the compiler's synthesis, not a sentence from the paper.

## C01: Letting the test data inform target-based feature selection inflates cross-validated performance
- **Statement**: When the features a model may use are chosen by their association with the target in the whole dataset, before splitting, the held-out participants' own target values help decide which features are kept, so cross-validated performance is inflated relative to selecting features inside each training fold; the inflation can turn a phenotype that is not predictable at all into one that looks moderately predictable.
- **Conditions**: Univariate selection of the top 5% of connectome edges by the p-value of their Pearson correlation with the phenotype, followed by ridge regression (also SVR and CPM, see C10), 5-fold cross-validation repeated over 100 seeds, four developmental/young-adult datasets (N ≈ 424–7969) and three phenotypes, functional and structural connectomes. For ridge the median Δr was positive in all 12 dataset × phenotype cells; exceptions in other models: CPM lowered r for HBN matrix reasoning and SVR lowered q² slightly for ABCD attention problems. The size of the inflation varies widely by dataset and phenotype (see C06, C09). Untested: other selection rates or criteria, and unsupervised dimensionality reduction on pooled data (excluded by the paper).
- **Sources**:
  - 0.47 (HCPD attention problems Δr) ← paper p. 3, Results "Feature leakage" «and largest for attention problems (Δr = 0.47, Δq2 = 0.35)» [result]
  - 0.03 (HCPD age Δr) ← paper p. 3, Results "Feature leakage" «The inflation was small for age (Δr = 0.03, Δq2 = 0.05)» [result]
  - 0.01 → 0.48 (HCPD attention problems, gold vs leaky) ← paper p. 3 «the attention problems prediction went from chance-level (r = 0.01, q2 = −0.13) to moderate (r = 0.48, q2 = 0.22)» [result]
  - 0.03–0.52 (all datasets, paper) ← paper p. 4, Results "Evaluation of performance in additional datasets" «Feature leakage had varying effects based on the dataset and phenotype (Δr = 0.03–0.52, Δq2 = 0.01–0.47).» [result] — conflicts with the Source Data lower bound (D01)
  - 0.022–0.523 (ridge Δr range, 12 cells) ← SDC:105 «| Leaky feature selection | 0.022 | 0.523 |» [result]
  - −0.038 (CPM, minimum Δr) ← SDC:286 «| Leaky feature selection | -0.038 | 0.393 |» [result]
  - −0.009 (SVR, minimum Δq²) ← SDC:251 «| Leaky feature selection | -0.009 | 0.382 |» [result]
  - 0.05 (selected fraction) ← `run_leakage.py:53` «parser.add_argument("--per_feat", type=float, help="percentage of features", default=0.05)» [input]
- **Status**: supported
- **Falsification criteria**: Re-running the same pipeline (top-5% correlation-based selection, ridge, 5-fold CV × 100 seeds) on these or comparable datasets, the claim fails if the median r of the leaky-selection pipeline is not higher than the gold standard's in at least 10 of the 12 dataset × phenotype cells, or if the pooled median Δr (Fig. 7 style) is ≤ 0.
- **Proof**: [E01, E02, E05, E06, E07]
- **Evidence basis**: HCPD histograms (`evidence/figures/figure3.md`, `supp_figure1.md`); other datasets (`supp_figure5.md`, `supp_figure6.md`); pooled Δr distribution with leaky feature selection the most inflated pipeline (`figure7.md`); SVR/CPM (`supp_figure10.md`–`supp_figure13.md`); structural connectomes (`figure10.md`, `supp_figure14.md`); subsamples (`figure9.md`).
- **Dependencies**: none
- **Tags**: feature selection, data leakage, cross-validation, performance inflation

## C02: Duplicated participants that can fall on both sides of a split inflate performance, increasingly with the duplicated fraction
- **Statement**: When some participants' data occur more than once in a dataset and the copies are split independently, the model is tested partly on samples it was trained on, so cross-validated performance rises, and it rises further as the fraction of duplicated participants grows.
- **Conditions**: Exact copies of a random 5%, 10% or 20% of participants appended to the data, splits made at the row level (family structure ignored, `run_leakage.py:200-202`); ridge, SVR, CPM; functional and structural connectomes. The paper describes this as an extreme proxy: «subject leakage is not directly comparable to longitudinal or repeated measurements studies, since we are instead duplicating the exact same scan» (p. 12), so non-identical repeated scans (runs, tasks, time points) are untested. The effect is model-dependent: small for CPM (20% duplication Δr as low as 0.004), largest for SVR (C10).
- **Sources**:
  - «In all cases, subject leakage inflated prediction performance» ← paper p. 3, Results "Subject-level leakage" (HCPD) [result]
  - 0.28 / 0.04 / 0.14 (HCPD Δr at 20%) ← paper p. 3 «with 20% subject leakage having the greatest impact on attention problems (Δr = 0.28, Δq2 = 0.19), age (Δr = 0.04, Δq2 = 0.07), and matrix reasoning (Δr = 0.14, Δq2 = 0.11)» [result]
  - 0.06–0.29 (paper, all datasets) ← paper p. 4 «Subject leakage (20%) also inflated performance across all datasets and phenotypes (Δr = 0.06–0.29, Δq2 = 0.03–0.24).» [result] — conflicts with the Source Data lower bound (D02)
  - 0.039–0.291 (ridge, 12 cells) ← SDC:111 «| Subject leakage (20%) | 0.039 | 0.291 |» [result]
  - 0.025 / 0.045 / 0.080 (pooled median Δr at 5/10/20%) ← SDC:498 «| Subject leakage (5%) | 0.025 | 0.014 | 0.059 | 0.019 | 0.009 | 0.041 | 1200 |», SDC:495 «| Subject leakage (10%) | 0.045 | 0.029 | 0.111 | 0.039 | 0.020 | 0.074 | 1200 |», SDC:494 «| Subject leakage (20%) | 0.080 | 0.052 | 0.199 | 0.079 | 0.039 | 0.144 | 1200 |» [result]
  - 0.004–0.169 (CPM, 20%) ← SDC:292 «| Subject leakage (20%) | 0.004 | 0.169 |» [result]
  - 5/10/20 (%) ← `run_leakage.py:45-46` «'leak_family', 'leak_subj_5',» «'leak_subj_10', 'leak_subj_20',» [input]
- **Status**: supported
- **Falsification criteria**: With the same duplication procedure, the claim fails if 20% duplication gives a median Δr ≤ 0 in any ridge dataset × phenotype cell, or if the median Δr at 20% is not larger than at 5% in at least 9 of the 12 ridge cells.
- **Proof**: [E01, E02, E05, E06, E07]
- **Evidence basis**: HCPD dose–response (`figure5.md`, `supp_figure1.md`); other datasets (`supp_figure5.md`, `supp_figure6.md`); pooled ordering 20% > 10% > 5% (`figure7.md`); models and modality (`supp_figure10.md`–`supp_figure14.md`, `figure10.md`).
- **Dependencies**: none
- **Tags**: subject leakage, duplicate data, repeated measures, memorisation

## C03: Estimating confound regression on pooled data deflates, rather than inflates, measured performance
- **Statement**: Regressing covariates out of the connectivity data with coefficients estimated on training and test data together lowers cross-validated performance compared with estimating them in the training fold only, so leakage can bias brain–behaviour effect sizes downward as well as upward.
- **Conditions**: OLS regression of mean head motion (FD), sex and age (age not regressed when age is the target) from every edge; ridge, SVR, CPM; functional and structural connectomes. Ridge: Δr ≤ 0 in all 12 cells; SVR ≤ 0 in all cells; CPM maximum 0.000; HCPD structural connectomes: one slightly positive cell (matrix reasoning, Δr 0.004), and the paper calls the structural-connectome reductions «milder». The paper does not test why the deflation happens; it cites prior work. Mechanism untested; covariate sets other than motion/sex/age untested. The code's covariate regression adds no intercept column, unlike the Methods (D09); whether this changes the size of the deflation is unknown.
- **Sources**:
  - −0.06 / −0.02 / −0.09 (HCPD Δr) ← paper p. 3, Results "Covariate-related leakage" «leaky covariate regression decreased performance for attention problems (Δr = −0.06, Δq2 = −0.17), age (Δr = −0.02, Δq2 = −0.03), and matrix reasoning (Δr = −0.09, Δq2 = −0.08)» [result]
  - −0.09–0.00 (all datasets) ← paper p. 4 «leaky covariate regression was the only form of leakage that consistently deflated performance (Δr = −0.09–0.00, Δq2 = −0.17–0.00)» [result]
  - −0.092 to −0.001 (ridge, 12 cells) ← SDC:107 «| Leaky covariate regression | -0.092 | -0.001 |» [result]
  - −0.039 to 0.004 (structural connectomes) ← SDC:358 «| Leaky covariate regression | -0.039 | 0.004 |» [result]
  - −0.019 (pooled median Δr) ← SDC:502 «| Leaky covariate regression | -0.019 | -0.052 | -0.007 | -0.027 | -0.063 | -0.005 | 1200 |» [result]
- **Status**: supported
- **Falsification criteria**: Under the same pipeline, the claim fails if leaky covariate regression gives a median Δr > 0 in more than one of the 12 ridge dataset × phenotype cells, or a pooled median Δr ≥ 0.
- **Proof**: [E01, E02, E05, E06]
- **Evidence basis**: `figure4.md`, `supp_figure1.md`, `supp_figure5.md`, `supp_figure6.md`, `figure7.md` (the only box wholly below zero), `supp_figure10.md`–`supp_figure13.md`, `figure10.md`, `supp_figure14.md`.
- **Dependencies**: none
- **Tags**: confound regression, covariates, deflation, effect-size underestimation

## C04: Pooled ComBat site correction has little effect when sites within one harmonised study are corrected
- **Statement**: Estimating site-harmonisation parameters on training and test data together leaks little performance-relevant information when the sites belong to a single study with harmonised acquisition, so this form of leakage barely changes cross-validated performance in that regime.
- **Conditions**: ComBat applied within each dataset (ABCD, HBN, HCPD; PNC has no site field); the paper's own condition: «we are performing site correction within individual datasets, where the imaging parameters are generally harmonized across sites» (p. 11). *ARA assumption*: site is not strongly associated with the phenotypes in these datasets; the paper does not report this. The paper itself bounds the result: «we may underestimate the effects of site in other scenarios, such as when combining small datasets into one large study» (p. 11), and «if a patient group was scanned at Site A and the healthy control group at Site B, then site leakage would likely have a large impact» (p. 9). At small N single-run effects range in both directions (C07).
- **Sources**:
  - −0.01–0 (HCPD Δr) ← paper p. 3 «Leaky site correction had little effect on performance (Δr = −0.01-0, Δq2 = −0.01–0.01).» [result]
  - −0.01–0.00 (all datasets) ← paper p. 4 «leaky site correction (Δr = −0.01–0.00, Δq2 = −0.01–0.01) had little to no effect» [result]
  - −0.013 to 0.004 (ridge, 9 cells) ← SDC:106 «| Leaky site correction | -0.013 | 0.004 |» [result]
  - −0.004 (pooled median Δr) ← SDC:501 «| Leaky site correction | -0.004 | -0.008 | 0.000 | -0.002 | -0.004 | 0.000 | 900 |» [result]
- **Status**: supported (within the stated regime)
- **Falsification criteria**: In the same datasets at full sample size, the claim fails if pooled ComBat changes the median r by |Δr| ≥ 0.05 in any dataset × phenotype cell; outside the regime (sites confounded with diagnosis, or pooled heterogeneous studies) the claim makes no prediction.
- **Proof**: [E01, E02]
- **Evidence basis**: `figure4.md`, `supp_figure1.md`, `supp_figure5.md`, `supp_figure6.md`, `figure7.md`.
- **Dependencies**: none
- **Tags**: site correction, ComBat, harmonisation, preprocessing leakage

## C05: The impact of splitting relatives across folds is negligible when few participants have relatives and tends to grow as more of the sample does
- **Statement**: Ignoring family structure when splitting data inflates performance more when related participants make up a larger share of the sample: with mostly singleton families the effect is negligible, in a twin-only sample it is consistently positive though modest, and in a simulation it tends to grow as the share of participants from multi-member families rises. The share of relatives is not the only factor the paper names: the SI suggests, untested, that family leakage may matter more for complex models such as neural networks trained with larger datasets and more participants per family.
- **Conditions**: Family information exists only in ABCD and HCPD; most participants there had no relative in the dataset. Twin subset of ABCD (563 pairs) with ridge, SVR, CPM and random forest and seven phenotypes: twin leakage raised the median r in all 28 combinations, by very little for the random forest. The simulation trend is not monotonic at every step (Supplementary Fig. 4) and the paper calls the effects «still relatively small»; the simulation's single-member participants were not randomly drawn in the code (D12); the twin analysis fold count is inconsistent between text and caption (D04). Phenotype similarity between twins did not order the effect. Larger families, more participants per family and more flexible models are untested; the SI notes «family leakage may become increasingly impactful for complex models».
- **Sources**:
  - 471/605 and 5868/7969 (participants without relatives) ← paper p. 3 «(HCPD: 471/605, ABCD: 5868/7969 participants did not have family members)» [input]
  - 0.00–0.02 (full datasets) ← paper p. 4 «Family leakage (Δr = 0.00–0.02, Δq2 = 0.00)» [result]
  - 0.000–0.018 (ridge, ABCD and HCPD) ← SDC:108 «| Family leakage | 0.000 | 0.018 |» [result]
  - 563 pairs ← paper p. 4 «ABCD was restricted to only twins (N = 563 pairs of twins, 1126 participants total)» [input]
  - 0.04 / 0.02 (twin Δr) ← paper p. 4 «The inflation was Δr = 0.04 for age and Δr = 0.02 matrix reasoning and attention problems.» [result]
  - 0.044 / 0.021 / 0.015 (twin Δr, Source Data) ← SDC:411 «| Age | 0.044 |», SDC:412 «| Attention problems | 0.021 |», SDC:413 «| Matrix reasoning | 0.015 |» [result]
  - 0.001 (smallest twin Δr, random forest) ← SDC:424 «| attn | rf | 0.055 | 0.056 | 0.001 |» [result]
  - 0.012 (largest simulation Δ, attention problems at 90%) ← SDC:478 «| attn | 0.900 | 0.036 | 0.048 | 0.006 | 0.014 | 0.062 | 0.072 | 0.012 |» [result]
  - SI trend ← MOESM1 p. 4 «In general, the effects of leakage increased as the fraction of participants coming from families with multiple members increased (Figure S4). However, the effects were still relatively small.» [result]
  - other factors (untested) ← MOESM1 p. 3 «Although not tested, family leakage may become increasingly impactful for complex models, such as neural networks, that are trained with larger datasets and more participants per family.» and MOESM1 p. 4 «if there were many members per family, the model may more easily “memorize” the signature of family members, and the effects of leakage may be greater» [input]
  - 0.667 / 0.857 / 0.786 (Spearman, family fraction vs Δ median r, simulation) ← SDC:1201 «| age | 8 | 0.667 | 0.001 | 0.007 |», SDC:1202 «| attn | 8 | 0.857 | -0.000 | 0.007 |», SDC:1203 «| mr | 8 | 0.786 | -0.000 | 0.003 |» [result]
- **Status**: supported
- **Falsification criteria**: The claim fails if, in the twin-only subset, twin leakage does not raise the median r in at least 22 of the 28 model × phenotype combinations, or if in the full ABCD or HCPD samples family leakage changes any median r by more than 0.05. The trend part fails if, in the family-percentage simulation (Supplementary Fig. 4: ABCD, ridge, eight fractions 0.3–1.0, 100 seeds), the Spearman rank correlation between the fraction of participants from multi-member families and Δ = median r (family leakage) − median r (no leakage) is ≤ 0 for two or more of the three phenotypes, or Δ at fraction 1.0 is not larger than Δ at 0.3 for two or more of the three phenotypes (Source Data: ρ = 0.667, 0.857, 0.786; Δ at 1.0 larger than at 0.3 for all three, SDC:1201-1203).
- **Proof**: [E01, E02, E03, E04]
- **Evidence basis**: full datasets (`figure5.md`, `supp_figure5.md`, `figure7.md`); twin subset (`figure6.md`, `supp_figure2.md`, `supp_figure3.md`); simulation (`supp_figure4.md`; trend check in `evidence/results/source_data_check.md`, section "C05 check").
- **Dependencies**: none
- **Tags**: family structure, twins, non-independence, group-aware splitting

## C06: Inflating leaks tended to inflate weakly predictable phenotypes more than strongly predictable ones
- **Statement**: In these datasets, the leaks that inflate performance tended to change weakly predictable phenotypes more than strongly predictable ones, a tendency with exceptions rather than a rule; the paper suggests that leakage «may moreso affect» phenotypes with a weaker brain–behaviour association, and its hedged explanation is that when the genuine association is weak the model may rely mainly on patterns created by the leak, whereas a strong association is captured with or without it.
- **Conditions**: Three phenotypes and four datasets; the paper notes the effects «do not comprehensively test across all effect sizes» (p. 9). For feature leakage and 20% subject leakage across the 12 ridge cells the rank correlation between gold-standard r and Δr is about −0.7, descriptive of 12 non-independent cells (three phenotypes × four datasets), not an estimate with a confidence interval; in each of the four datasets attention problems, the phenotype with the lowest gold-standard r, had the largest Δr for both leaks. There is no relationship for leaky covariate regression. Exceptions: in ABCD the gains are small and similar across phenotypes (feature leakage Δr 0.044 / 0.064 / 0.032 and 20% subject leakage 0.048 / 0.068 / 0.056 for age / attention problems / matrix reasoning), so matrix reasoning, not age, had the smallest gain from feature leakage, and with SVR and CPM age gained slightly more than attention problems from feature leakage in ABCD (SVR Δr 0.038 vs 0.032, CPM 0.036 vs 0.032; ARA-computed from the medians at SDC:193, 199, 263, 269); in the ABCD twin analysis age, the best-predicted phenotype, had the largest twin-leakage gain in all four models (`supp_figure2.md`); ABCD's small feature-leakage gains are discussed in C09. *ARA interpretation*: baseline strength is confounded with phenotype identity and measurement (age is measured without rater noise), so the design cannot separate "weak association" from "noisy target".
- **Sources**:
  - HCPD pattern ← paper p. 3 «Notably, age had a strong baseline performance and was minimally affected by feature leakage, whereas attention problems had the worst baseline performance and was most affected by feature leakage.» [result]
  - paper's hedged generalisation ← paper p. 9 «This result suggests that leakage may moreso affect phenotypes with a weaker brain-behavior association.» [result]
  - −0.685 (Spearman, gold r vs feature-leakage Δr, 12 ridge cells) ← SDC:1180 «| Leaky feature selection | 12 | -0.685 |» [result]
  - −0.699 (Spearman, gold r vs 20% subject-leakage Δr) ← SDC:1181 «| Subject leakage (20%) | 12 | -0.699 |» [result]
  - 0.063 (Spearman, leaky covariate regression) ← SDC:1182 «| Leaky covariate regression | 12 | 0.063 |» [result]
  - lowest-baseline phenotype has the largest Δr in 4/4 datasets (both leaks) ← SDC:1188 «| Leaky feature selection | abcd | Attention problems | Attention problems | yes |» … SDC:1195 «| Subject leakage (20%) | pnc | Attention problems | Attention problems | yes |» (all eight rows SDC:1188-1195 read "yes") [result]
  - ABCD with SVR and CPM (gold / leaky feature selection medians; Δr computed from them) ← SDC:193 «| Gold standard | 0.240 | 0.123 | 0.250 |», SDC:199 «| Leaky feature selection | 0.278 | 0.155 | 0.268 |», SDC:263 «| Gold standard | 0.161 | 0.108 | 0.181 |», SDC:269 «| Leaky feature selection | 0.197 | 0.140 | 0.185 |» [result]
  - ABCD exceptions ← SDC:90 «| Leaky feature selection | 0.044 | 0.064 | 0.032 |», SDC:96 «| Subject leakage (20%) | 0.048 | 0.068 | 0.056 |» [result]
- **Status**: supported as a tendency (feature and 20% subject leakage, three phenotypes, four datasets; exceptions in Conditions)
- **Falsification criteria**: Across the 12 ridge dataset × phenotype cells, the claim fails if the Spearman correlation between gold-standard median r and Δr is above −0.5 for feature leakage or for 20% subject leakage, or if, for either leak, the phenotype with the lowest gold-standard median r does not have the largest Δr in at least three of the four datasets (Source Data: ρ = −0.685 and −0.699; four of four datasets for both leaks). In a new study with more phenotypes spanning a range of baseline r, it fails if that rank correlation is ≥ 0 or its 95% bootstrap confidence interval (resampling phenotypes) includes 0.
- **Proof**: [E01, E02, E03]
- **Evidence basis**: `figure3.md`, `figure5.md`, `supp_figure5.md` (attention problems in HBN, HCPD and PNC has near-zero baseline and the largest inflation); exception in `figure6.md`/`supp_figure2.md`; per-dataset check in `evidence/results/source_data_check.md`, section "C06 check".
- **Dependencies**: C01, C02
- **Tags**: effect size, weak signal, phenotype, vulnerability to leakage

## C07: In small samples the effect of a leak on a single evaluation is unpredictable; repeating cross-validation narrows but does not remove it
- **Statement**: The change that a given leak causes in one cross-validation estimate becomes more variable, in both directions, as the sample shrinks, so a single evaluation on a small sample can be inflated or deflated by leakage unpredictably; taking the median over many random splits shrinks this variability for the near-null leaks (site, covariate, family) but leaves the systematic inflation from feature and subject leakage.
- **Conditions**: Subsamples of N = 100, 200, 300, 400; 10 resamples × 10 cross-validation seeds; ABCD resampled from its four largest sites; ridge only. The paper hedges: «the overall trends suggest that leakage may be more unpredictable and thus dangerous in small samples» and names an exception, HBN age. Only 10 CV iterations were used, fewer than the ≥100 the paper recommends. The paper's quoted single/multiple ranges for leaky site correction are swapped relative to the Source Data (D03).
- **Sources**:
  - −0.34 to 0.25 vs −0.12 to 0.13 (family leakage, ABCD MR) ← paper p. 5 «for matrix reasoning prediction in ABCD, Δr for family leakage ranged from −0.34 to 0.25 for N = 100 and from −0.12 to 0.13 for N = 400» [result] (Source Data N = 100 minimum is −0.350, D25)
  - −0.350 to 0.250 (N = 100) ← SDC:802 «| abcd | Matrix reasoning | Family leakage | 100 | -0.000 | -0.350 | 0.250 | 100 |» [result]
  - −0.017 to 0.037 (median over 10 seeds, N = 400) ← SDC:1014 «| abcd | Matrix reasoning | Family leakage | 400 | -0.000 | -0.017 | 0.037 | 10 |» [result]
  - reduced but not eliminated ← paper p. 5 «Overall, performing multiple iterations of k-fold cross-validation reduced, but did not eliminate, the effects of leakage.» [result]
  - matched-count spread and sign checks ← SDC:1209 «| Family leakage | 24 | 24 |», SDC:1210 «| Leaky covariate regression | 48 | 44 |», SDC:1212 «| Leaky site correction | 36 | 30 |», SDC:1220 «| Leaky feature selection | 480 | 0 | 0.028 |», SDC:1221 «| Subject leakage (20%) | 480 | 0 | 0.033 |», SDC:1227 «| 51 | 51 |» [result]
  - 10 × 10 ← `leakage_sample_size.py:81-82` «num_resamples = 10  # how many times data will be resampled» «num_kfold_repeats = 10  # number of iterations of cross-validation» [input]
- **Status**: supported (hedged as in the paper)
- **Falsification criteria**: The claim fails if, for a majority of the 51 dataset × phenotype × leakage-type combinations in Fig. 9, the range (max − min) of single-run Δr at N = 100 is not larger than at N = 400. The narrowing part is tested on matched counts (10 values each, same 10 resamples): it fails if, for the near-null leaks (site, covariate, family; 108 dataset × phenotype × N combinations), the SD across resamples of Δr computed from medians over 10 CV seeds (Supp. Fig. 9) is not smaller than the SD across the same resamples of single-run Δr from one CV seed (median of that SD over the 10 seeds) in at least half of the combinations. The "does not remove" part fails if more than 5% of the 960 resample-level median-over-10-seeds Δr values for feature leakage and 20% subject leakage are ≤ 0. (Source Data: 51 of 51 ranges larger at N = 100; SD smaller in 98 of 108 near-null combinations, 24/24 family, 44/48 covariate, 30/36 site; 0 of 960 values ≤ 0, minimum 0.028; SDC:1209-1227.)
- **Proof**: [E07, E08]
- **Evidence basis**: `figure9.md`, `supp_figure9.md`, full tables in `evidence/results/source_data_check.md` (sections "Fig. 9", "Supp. Fig. 9" and "C07 check").
- **Dependencies**: C01, C02, C04, C05
- **Tags**: sample size, variability, repeated cross-validation, train/test split

## C08: Leakage changes what a model learns, not only how well it scores
- **Statement**: Leaky pipelines can learn different brain–phenotype weights from a non-leaky pipeline, so leakage can mislead neurobiological interpretation even when its effect on performance is small; feature selection on pooled data moves the weights most, partly by construction because it fixes a single feature subset across folds.
- **Conditions**: Ridge only; similarity measured as the correlation of fold-averaged coefficients with the gold standard (r_coef) and as the rank correlation of selected-edge counts over 55 subnetworks. Family and 20% subject leakage changed coefficients moderately; leaky site correction and leaky covariate regression left them close to the gold standard. Omitting covariate regression (not leakage, C11) changes them as much as feature leakage. The paper's explanation for feature leakage: «the leaky feature selection relies on one feature subset, whereas the gold standard pipeline selects a different subset of features for each fold» (p. 9). Other interpretation methods (e.g. permutation importance) untested.
- **Sources**:
  - 0.39–0.72 (leaky feature selection r_coef) ← paper p. 5 «leaky feature selection was, unsurprisingly, the most dissimilar to the gold standard coefficients (median rcoef = 0.39–0.72)» [result]
  - 0.394–0.722 ← SDC:526 «| Leaky feature selection | 0.394 | 0.722 |» [result]
  - 0.79–0.94 / 0.74–0.93 ← paper p. 5 «Other forms of leakage that notably affected the coefficients included family leakage (median rcoef = 0.79–0.94) and 20% subject leakage (median rcoef = 0.74–0.93).» [result]
  - interpretation ← paper p. 9 «we found that leakage also affected model interpretation, and therefore neurobiological interpretation» [result]
- **Status**: supported
- **Falsification criteria**: The claim fails if, with the same pipelines, the median r_coef between leaky feature selection and the gold standard is ≥ 0.9 in at least 7 of the 12 dataset × phenotype cells, or if the 20% subject-leakage median r_coef is ≥ 0.95 in every cell.
- **Proof**: [E09]
- **Evidence basis**: `figure8.md`, `supp_figure7.md`, `supp_figure8.md`.
- **Dependencies**: C11
- **Tags**: interpretability, model coefficients, neurobiological interpretation

## C09: Very large samples blunt the inflation from feature-selection leakage
- **Statement**: With thousands of participants, leaking the test fold into feature selection adds little performance, whereas with hundreds of participants the same leak inflates performance much more; the paper's explanation, which no experiment here measures directly, is that with thousands of participants the selected features are likely robust across training folds, so features ranked on the whole dataset largely coincide with those ranked on any training fold.
- **Conditions**: The comparison across datasets confounds sample size with other dataset differences (age range, scan length, sites, phenotype measures); the within-ABCD comparison (full N ≈ 7800–7969 vs subsamples of 100–400 from four sites) supports sample size as the driver. *ARA interpretation*: the subsample comparison is the stronger evidence; the paper argues from the cross-dataset comparison. The paper's sentence that ABCD was least affected holds for attention problems and matrix reasoning but not for age, where HBN and HCPD inflated less (D18).
- **Sources**:
  - paper's explanation ← paper p. 7 «Notably, the effects of feature leakage were smaller in ABCD due to its large sample size. In other words, when using thousands of samples, the selected features are likely robust across different folds of training data.» [result]
  - paper's dataset statement ← paper p. 4 «The dataset with the largest sample size (ABCD), was least affected by leaky feature selection» [result]
  - 0.044 / 0.064 / 0.032 (ABCD full-sample Δr) and 0.022 (HBN age) ← SDC:90 «| Leaky feature selection | 0.044 | 0.064 | 0.032 | 0.022 | 0.523 | 0.093 | 0.031 | 0.470 | 0.171 | 0.087 | 0.434 | 0.205 |» [result]
  - 0.569 / 0.529 / 0.577 (ABCD subsample N = 400 median Δr) ← SDC:773 «| abcd | Age | Leaky feature selection | 400 | 0.569 | 0.411 | 0.760 | 100 |», SDC:793 «| abcd | Attention problems | Leaky feature selection | 400 | 0.529 | 0.361 | 0.677 | 100 |», SDC:813 «| abcd | Matrix reasoning | Leaky feature selection | 400 | 0.577 | 0.094 | 0.709 | 100 |» [result]
- **Status**: supported (with the age exception across datasets)
- **Falsification criteria**: The claim fails if, in ABCD, the median feature-leakage Δr in subsamples of N = 400 is not larger than at the full sample for a given phenotype, or if a dataset of N > 5000 shows feature-leakage Δr above 0.2 under the same pipeline.
- **Proof**: [E02, E07]
- **Evidence basis**: full-sample ABCD (`supp_figure5.md`, `supp_figure6.md`) vs ABCD subsamples (`figure9.md`).
- **Dependencies**: C01
- **Tags**: sample size, feature selection, ABCD, stability of selected features

## C10: The ordering of leakage types holds across model classes and connectome types, while effect sizes depend on the model
- **Statement**: Which leaks matter is stable across a linear penalised model, a kernel model and a summed-edge linear model, and across functional and structural connectomes (feature and duplicate-subject leakage inflate most, pooled confound regression deflates, pooled site correction and family leakage are near-null), but how much each leak matters depends on the model: the summed-edge model is inflated least by feature and duplicate-subject leakage and the kernel model most by duplicate subjects.
- **Conditions**: Ridge, RBF-kernel SVR and CPM with the same 5% feature selection; structural connectomes only in HCPD (N = 635). Exceptions: CPM feature leakage lowered r for HBN matrix reasoning; in structural connectomes leaky covariate regression had milder effects and omitting covariate regression lowered matrix-reasoning r. *ARA interpretation*: CPM's lower sensitivity is consistent with its collapsing all selected edges into one summary score with a single fitted slope, which limits how much it can exploit leaked information; the paper does not test this. Neural networks and other flexible models untested (the paper expects them to be «likely more susceptible to leakage»).
- **Sources**:
  - model comparison ← paper p. 6 «Notably, CPM was less affected by leaky feature selection (Δr = −0.04–0.39, Δq2 = 0.00–0.38) compared to ridge regression (Δr = 0.02–0.52, Δq2 = 0.02–0.47) and SVR (Δr = 0.02–0.48, Δq2 = −0.01–0.38).» [result]
  - subject leakage by model ← paper p. 6 «subject leakage had the largest effect on SVR (Δr = 0.06–0.45, Δq2 = 0.10–0.31), followed by ridge regression (Δr = 0.04–0.29, Δq2 = 0.03–0.24) and CPM (Δr = 0.00–0.17, Δq2 = 0.00–0.16)» [result]
  - 0.059–0.447 (SVR, 20%) ← SDC:222 «| Subject leakage (20%) | 0.059 | 0.447 |» [result]
  - −0.038–0.393 (CPM feature leakage) ← SDC:286 «| Leaky feature selection | -0.038 | 0.393 |» [result]
  - 0.075–0.568 (structural connectomes, feature leakage Δr) ← SDC:356 «| Leaky feature selection | 0.075 | 0.568 |» [result]
  - 0.07–0.57 (paper, structural) ← paper p. 6 «The forms of leakage that most inflated the performance were feature leakage (Δr = 0.07–0.57, Δq2 = 0.12–0.52) and subject leakage (Δr = 0.05–0.27, Δq2 = 0.06–0.20).» [result]
  - trends similar ← paper p. 6 «Regardless of differences in the size of the effects across models, the trends were generally similar.» [result]
- **Status**: supported
- **Falsification criteria**: The claim fails if, for one of these model classes or connectome types under the same pipeline, leaky covariate regression gives a positive median Δr in more than half of the cells, or feature leakage gives a non-positive median Δr in more than half of the cells; the model-dependence part fails if CPM's 20%-subject-leakage Δr range exceeds ridge's.
- **Proof**: [E05, E06]
- **Evidence basis**: `supp_figure10.md`–`supp_figure13.md` (SVR, CPM), `figure10.md`, `supp_figure14.md` (structural connectomes).
- **Dependencies**: C01, C02, C03, C04
- **Tags**: robustness, model class, SVR, CPM, structural connectome

## C11: Legitimate preprocessing choices change both performance and learned weights, and r and q² can disagree about the direction
- **Statement**: Whether confounds are regressed out, a legitimate analysis choice and not leakage, changes both the apparent predictive performance and the learned weights, and the two common metrics can move in opposite directions, so reported performance depends on confound handling independently of leakage.
- **Conditions**: Covariates = mean FD, sex, age (age kept when it is the target); site correction = ComBat. Omitting site correction had almost no effect except a small one in ABCD (21 sites). The paper treats these as «not the main focus». Which choice is "right" is application-dependent (Discussion, p. 9-10). The code's covariate regression adds no intercept column, unlike the Methods (D09); whether this changes the size of these effects is unknown.
- **Sources**:
  - r up, q² mixed ← paper p. 3 «not regressing out covariates inflated r but had varying effects on q2 for all three phenotypes, including attention problems (Δr = 0.05, Δq2 = −0.08), age (Δr = 0.06, Δq2 = 0.11), and matrix reasoning (Δr = 0.05, Δq2 = 0.01)» [result]
  - site correction ← paper p. 4 «While excluding site correction had little to no effect in HCPD or HBN, there was a small effect in ABCD (Δr = 0.01–0.02, Δq2 = 0.00–0.01).» [result]
  - 0.31–0.84 (coefficients without covariate regression) ← paper p. 5 «Meanwhile, excluding covariate regression (median rcoef = 0.31–0.84) or excluding both covariate regression and site correction (median rcoef = 0.32–0.81) resulted in moderate coefficient changes.» [result]
  - 0.312–0.835 ← SDC:523 «| No covariate regression | 0.312 | 0.835 |» [result]
  - opposite signs of Δr and Δq² (no covariate regression, ridge) ← SDC:1240 «| hcpd | Attention problems | 0.047 | -0.076 | yes |», SDC:1243 «| pnc | Attention problems | 0.019 | -0.023 | yes |», SDC:1244 «| pnc | Matrix reasoning | 0.020 | -0.019 | yes |» [result]
- **Status**: supported
- **Falsification criteria**: The claim fails if omitting covariate regression changes the median r by less than 0.01 and leaves the median r_coef ≥ 0.95 in every dataset × phenotype cell. The metric-disagreement part fails if, for "no covariate regression" (ridge, 12 dataset × phenotype cells), no cell has median Δr and median Δq² of opposite sign with both |Δ| ≥ 0.01 (Source Data: three such cells, HCPD and PNC attention problems and PNC matrix reasoning; SDC:1240-1244).
- **Proof**: [E01, E02, E09]
- **Evidence basis**: `figure2.md`, `supp_figure1.md`, `supp_figure5.md`, `supp_figure6.md`, `figure8.md`; sign check in `evidence/results/source_data_check.md`, section "C11 check".
- **Dependencies**: none
- **Tags**: analysis choices, covariate regression, metrics, q², multiverse

## C12: Standardising the target on pooled data is a leak that r and q² cannot detect
- **Statement**: Standardising (z-scoring) the phenotype with the mean and standard deviation of the whole dataset before cross-validation is formally leakage, but correlation and cross-validated R² do not register it for models whose predictions rescale with the target, so measuring it requires a scale-sensitive metric; this is why the paper dropped it.
- **Conditions**: The published paper reports no z-scoring results; the evidence is the paper's Methods sentence, the Peer Review File, and z-scoring rows that remain in the Source Data (D14). In those rows the leaky z-scoring pipeline equals the gold standard to three decimals for CPM and for ridge on structural connectomes, but differs slightly for SVR. *ARA interpretation*: SVR's fixed ε-insensitive loss is not scale-equivariant, so rescaling the target changes the fitted model rather than exposing leakage. Error metrics such as MSE/MAE were not studied.
- **Sources**:
  - paper ← paper p. 11, Methods "Selection of forms of leakage" «this form of leakage was not investigated in this work because it is insensitive to the most common evaluation metrics in prediction using neuroimaging connectivity (Pearson’s r, q2)» [input]
  - reviewer ← MOESM2 p. 2 «Since you have used metrics that are mathematically guaranteed to be insensitive to it, it is equivalent to not having performed a z-scoring analysis.» [input]
  - 0.000 (CPM, leaky z-score Δr range) ← SDC:285 «| Leaky z-score (removed from paper) | -0.000 | 0.000 |» [result]
  - 0.000 (ridge, structural connectomes, Δr range) ← SDC:355 «| Leaky z-score (removed from paper) | -0.000 | 0.000 |» [result]
  - −0.015 to 0.011 (SVR) ← SDC:215 «| Leaky z-score (removed from paper) | -0.015 | 0.011 |» [result]
- **Status**: supported for CPM (all four functional-connectome datasets) and for ridge on HCPD structural connectomes only; the Source Data tabulated here hold no full-sample functional-connectome ridge z-score rows
- **Falsification criteria**: The claim fails if, in the Source Data, the leaky z-score pipeline differs from the gold standard by more than 0.001 in median r or q² in any CPM cell (four functional-connectome datasets × three phenotypes) or any ridge cell (HCPD structural connectomes × three phenotypes).
- **Proof**: [E10]
- **Evidence basis**: `evidence/results/source_data_check.md` (CPM, SVR and structural-connectome sections, rows marked "removed from paper"); `evidence/results/discrepancies.md` D14.
- **Dependencies**: none
- **Tags**: target standardisation, metric sensitivity, dead end, evaluation design
