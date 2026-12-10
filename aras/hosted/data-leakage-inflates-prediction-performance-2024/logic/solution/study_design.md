# Study design

## Factors
| Factor | Levels | Source |
|---|---|---|
| Dataset | ABCD (N 7822–7969), HBN (N 1024–1201), HCPD (N 424–605), PNC (N 1119–1126 in the Results introduction, p. 2; 1104–1126 in Results "Effect of sample size", p. 5; Methods p. 10 give 1104 for attention problems and 1119 for matrix reasoning; D05) | Methods pp. 10–11; Results pp. 2, 5 |
| Phenotype | age, attention problems, matrix reasoning | Results p. 2 |
| Pipeline | gold standard; 3 non-leaky alternatives (no covariate regression, no site correction, no site or covariate correction); leaky feature selection; leaky site correction; leaky covariate regression; family leakage; subject leakage 5%, 10%, 20% | Fig. 1, p. 2 |
| Model | ridge (all analyses); SVR and CPM (sensitivity); random forest (twin analysis) | p. 12, SI p. 3 |
| Connectome | functional (all datasets); structural (HCPD DTI) | p. 12 |
| Sample size | full dataset; N = 100, 200, 300, 400 | p. 12 |
| Cross-validation seed | 0–99 (full datasets); 10 seeds per resample (sample-size analysis) | p. 12; [run_leakage.py:50-53](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L50-L53) |

Not every pipeline applies to every dataset: site-related pipelines are not applicable to PNC (no site variable); family leakage applies only to ABCD and HCPD.

## Experiments (see experiments.md)
- E01: full factorial of pipelines × phenotypes in HCPD (ridge, 100 seeds).
- E02: same in ABCD, HBN, PNC.
- E03: ABCD twin subset (563 complete pairs), 7 phenotypes, 4 models, gold vs twin leakage.
- E04: ABCD simulation with 30–100% of participants from multi-member families.
- E05: SVR and CPM in all datasets.
- E06: HCPD structural connectomes.
- E07–E08: sample size 100–400, 10 resamples × 10 seeds; single-run vs median-of-10 Δr.
- E09: ridge coefficients and subnetwork feature-selection similarity versus the gold standard.
- E10: leaky z-scoring (in code and Source Data; dropped from the paper).

## Outcome measures
- Median r and q² over seeds; Δr and Δq² relative to the gold standard.
- r_coef (coefficient correlation with the gold standard) and r_spearman,network (subnetwork selection similarity).
- MAE ratio of twin phenotype similarity (twin analysis).

## Statistical analysis
No significance tests are reported for the leakage effects; the paper reports medians, ranges and distributions over seeds (boxplots/histograms). Not specified in paper: any multiple-comparison correction (none is applied).
