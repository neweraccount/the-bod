# Problem Specification

## Observations

### O1: Leakage is widespread in machine-learning-based science
- **Statement**: A meta-review across 17 fields identified 329 papers containing leakage and described eight leakage types; leakage «often led to inflated model performance and consequently decreased reproducibility».
- **Evidence**: paper p. 1, Introduction: «A recent meta-review of machine learning highlighted the prevalence of leakage across 17 fields17. Three hundred twenty-nine papers were identified as containing leakage.» (ref. 17, Kapoor & Narayanan 2023)
- **Implication**: Published neuroimaging prediction results may include leaky pipelines; how much that matters is an empirical question.

### O2: Leakage has been flagged in predictive neuroimaging specifically
- **Statement**: In a review of predictive neuroimaging, 10 of 57 studies may have leaked information by doing dimensionality reduction on the whole dataset before splitting.
- **Evidence**: paper p. 1: «In another review specific to predictive neuroimaging, ten of the 57 studies may have leaked information by performing dimensionality reduction across the whole dataset prior to train/test splitting18.» (ref. 18, Poldrack et al. 2020)
- **Implication**: Pooled-data preprocessing steps are a realistic failure mode in the field.

### O3: Leakage has already produced a retracted high-profile result
- **Statement**: A youth suicidal-ideation prediction paper had no predictive power once feature-selection leakage was removed; it was retracted after 254 citations.
- **Evidence**: paper p. 7, Discussion: «The original paper, which has now been retracted, received 254 citations since its publication in 2017 according to Google Scholar.» (ref. 36, Verstynen & Kording 2023)
- **Implication**: Feature leakage can change a conclusion, not only a number.

### O4: Large neuroimaging cohorts contain related participants, multiple sites and covariates
- **Statement**: ABCD (21 sites, 6903 unique families among 7969 participants) and HCPD (4 sites, 536 families among 605 participants) include relatives; most participants nonetheless have no relative in the dataset (HCPD 471/605, ABCD 5868/7969).
- **Evidence**: paper pp. 10 and 3 (Methods dataset sections; Results «(HCPD: 471/605, ABCD: 5868/7969 participants did not have family members)»)
- **Implication**: Pipelines must handle nested dependencies (families, sites) and covariates; each handling step is a place where leakage can occur, and whether it matters may depend on how many relatives there are.

### O5: Brain–behaviour effects are often weak, and small samples are common
- **Statement**: The three benchmark phenotypes span strong (age), moderate (matrix reasoning) and poor (attention problems) predictability, and small samples remain common despite being less reproducible.
- **Evidence**: paper p. 2: «with strong prediction performance for age, moderate performance for matrix reasoning, and poor performance for attention problems»; p. 5: «Yet, although these can lead to less reproducible results21, smaller sample sizes are common in neuroimaging studies.»
- **Implication**: The consequences of leakage may differ by effect size and sample size, which a benchmark should vary.

## Gaps

### G1: The size of leakage-induced inflation in neuroimaging prediction is unknown
- **Statement**: Despite its prevalence, how much each common form of leakage changes connectome-based prediction performance had not been quantified.
- **Caused by**: O1, O2, O3
- **Existing attempts**: Feature-selection leakage was shown to inflate performance on random data (Whelan & Garavan 2014, ref. 64); cross-validated vs non-cross-validated covariate regression was compared (Snoek et al. 2019, ref. 38; Chyzhyk et al. 2022, ref. 40); hyperparameter selection in the test data «has been previously studied in neuroimaging49» (p. 11; ref. 49, Hosseini et al. 2020).
- **Why they fail**: They cover single leakage types, often on synthetic or single datasets; the paper states: «Despite the prevalence and concern of leakage, the severity of performance inflation due to leakage in neuroimaging predictive models remains unknown.» (p. 1–2)

### G2: Effects of leakage on model interpretation are not established
- **Statement**: Two pipelines can have similar performance but learn different brain–behaviour relationships; whether leakage changes the learned coefficients was not known.
- **Caused by**: O1
- **Existing attempts**: Not specified in paper.
- **Why they fail**: Performance-only comparisons «only tells part of the story» (p. 4).

### G3: The interaction of leakage with sample size is unknown
- **Statement**: Whether leakage is more harmful at the small sample sizes typical of neuroimaging was untested.
- **Caused by**: O5
- **Existing attempts**: Large-sample reproducibility work on association studies (Marek et al. 2022, ref. 21).
- **Why they fail**: Not specific to leakage.

### G4: Whether family structure matters for prediction was unresolved
- **Statement**: Family structure is «often ignored in neuroimaging datasets, unless it is being explicitly studied» (p. 11), and a null effect in full datasets could reflect the small share of related participants (raised by a reviewer, Peer Review File p. 2).
- **Caused by**: O4
- **Existing attempts**: Family-aware permutation testing (Winkler et al. 2015, ref. 65).
- **Why they fail**: They address inference, not cross-validated prediction.

## Key Insight
- **Insight**: Treat each leakage form as a single, controlled modification of an otherwise correct (gold-standard) cross-validated pipeline, and measure its effect as the difference in performance (and in coefficients) against that gold standard across several large datasets, phenotypes of different predictability, models, connectome types and sample sizes; this turns "leakage is bad" into a quantitative map of which leaks matter, in which direction, and when.
- **Derived from**: O1, O2, O4, O5
- **Enables**: A ranking of leakage types by impact (feature and subject leakage inflate most; pooled covariate regression deflates; pooled site correction and family leakage are near-null in these datasets), and the conditions that tend to amplify them (weak effects, small samples, many relatives).

## Assumptions
- A1: The gold-standard pipeline (within-fold covariate regression, ComBat and feature selection, family-aware splits) is free of the studied leakage forms.
- A2: Differences between a pipeline and the gold standard on the same data and seeds are attributable to the modified step. This holds only approximately for two pipelines, which in the code differ from the gold standard in more than one step: leaky feature selection also selects on covariate-unadjusted features (`evidence/results/discrepancies.md` D17; bears on C01 and C08), and subject leakage also splits by row, ignoring family structure in ABCD and HCPD (`run_leakage.py:200-202`; bears on C02 and C08).
- A3: Duplicated scans are an acceptable, extreme proxy for repeated-measurement leakage («we can use repeated subjects to demonstrate the concept of leakage», p. 12).
- A4: Site correction within a single harmonised study is representative of common practice; the paper notes this may underestimate site effects when combining heterogeneous datasets (p. 11).
- A5: Pearson r and q² are adequate performance metrics («r is the most common performance metric in neuroimaging trait prediction studies», p. 10).
