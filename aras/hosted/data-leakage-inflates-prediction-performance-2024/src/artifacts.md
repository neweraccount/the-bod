# Code artifacts

Repository `mattrosenblatt7/leakage_neuroimaging`, pinned commit `0980c685342131b34958c3f00cdc3f6512de84ac`. No code is copied into this ARA; links point to the pinned commit. Input data paths in the scripts point to the authors' computing cluster and are not reproduced here.

## Main leakage analysis
- **File**: [run_leakage.py](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py) (332 lines)
- **Purpose**: Runs one pipeline (`--leakage_type`) for one model (`--model_type ridge|svr|cpm`) across every dataset and phenotype, for seeds `--start_seed`..`--end_seed` (default 0–99); `--dti 1` switches to HCPD structural connectomes.
- **Pipelines**: `gold`, `gold_zscore`, `leak_zscore`, `leak_feature`, `leak_site`, `leak_covars`, `leak_family`, `leak_subj_5`, `leak_subj_10`, `leak_subj_20`, `gold_minus_site`, `gold_minus_covars`, `gold_minus_site_covars` ([:42-49](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L42-L49)).
- **Outputs**: one `.npz` per dataset × phenotype × seed with predicted and observed phenotype, fold assignment and (ridge only) fold-averaged coefficients ([:315-332](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L315-L332)).
- **Key lines**: subject leakage [:153-165](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L153-L165); leaky feature selection [:168-172](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L168-L172); leaky covariate regression [:185-188](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L185-L188); leaky ComBat [:191-197](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L191-L197); family-aware folds [:200-226](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L200-L226); within-fold covariate regression [:239-249](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L239-L249); within-fold ComBat [:252-266](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L252-L266); within-fold feature selection [:269-275](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L269-L275); models [:278-312](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L278-L312).
- **Known issues**: line 135 is the text `skip if file exists already` without a comment marker, so the file fails to parse (D11); covariate matrix has no intercept column (D09); misleading inner-CV comment (D21).
- **Experiments**: E01, E02, E05, E06, E09, E10.

## Sample-size analysis
- **File**: [leakage_sample_size.py](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py) (310 lines)
- **Purpose**: For one pipeline, resample size (`--resample_size 100|200|300|400`) and resample seed (`--resample_seed`), draws a subsample from each dataset and runs 10 repeats of 5-fold nested cross-validation with ridge regression.
- **Key lines**: resample-size choices [:54](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L54); ABCD restricted to its four largest sites [:131-139](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L131-L139); family-wise resampling [:141-148](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L141-L148); 10 k-fold repeats [:153](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L153); inner CV [:294](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L294).
- **Known issues**: inner CV uses 5 folds for ABCD too (D22); truncation can split the last family (D23).
- **Experiments**: E07, E08.

## Twin analysis
- **File**: [family_analysis/run_twin_analysis.py](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py) (238 lines)
- **Purpose**: In ABCD complete twin pairs, compares gold standard (family-aware folds) with twin leakage (participant-level folds) for ridge, SVR, CPM and random forest, for one phenotype (`--pheno`: four CBCL syndrome scales, age, matrix reasoning, attention) and one seed.
- **Key lines**: `k = 20` outer folds [:61](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L61) (paper says 5-fold; D04); models [:74](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L74); complete pairs [:96-97](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L96-L97); site filter [:104-112](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L104-L112) (D24); within-fold covariate regression and ComBat [:160-181](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L160-L181); random forest [:211-213](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L211-L213).
- **Outputs**: one `.csv` per seed and phenotype with model, pipeline, seed and Pearson r.
- **Experiments**: E03.

## Family-percentage simulation
- **File**: [family_analysis/run_family_leakage_simulation.py](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_family_leakage_simulation.py) (225 lines)
- **Purpose**: Builds ABCD subsets in which 30–100% of participants belong to multi-member families and compares gold standard with family leakage (ridge) for age, matrix reasoning and attention problems.
- **Key lines**: percentages [:112-113](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_family_leakage_simulation.py#L112-L113); deterministic choice of single-member participants [:116-118](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_family_leakage_simulation.py#L116-L118) (D12); sites with ≥10 participants [:129-131](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_family_leakage_simulation.py#L129-L131); inner CV 2 folds [:214](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_family_leakage_simulation.py#L214).
- **Outputs**: `.npz` per percentage, phenotype and seed.
- **Experiments**: E04.

## Plotting notebook
- **File**: [make_plots.ipynb](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/make_plots.ipynb)
- **Purpose**: Recreates Figs. 2–10 and Supplementary Figs. 1–14 from `data/source_data.xlsx` (downloaded from the repository's `main` branch) and `data/pheno_similarity.csv`; drops the z-scoring pipelines before plotting («# NEW: drop z-score»).
- **Known issues**: the paper says plots use a `processed.csv` (D15); the "Supplementary Figures 10 and 12" header also produces Supp. Figs. 11 and 13 (D16).
- **Experiments**: all (plots).

## Source Data workbook
- **File**: [data/source_data.xlsx](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/data/source_data.xlsx)
- **Purpose**: Per-seed (or per-resample) performance values behind every figure, one sheet per figure (`figure_2`…`figure_10`, `figure_s1`…`figure_s14`). Byte-identical to the journal's Source Data file. Contains only aggregate model-performance values, no participant-level data.
- **Used by**: `evidence/results/source_data_check.py` (ARA-authored), which produced `evidence/results/source_data_check.md`.

## Phenotype similarity table
- **File**: [data/pheno_similarity.csv](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/data/pheno_similarity.csv)
- **Purpose**: For each of the 7 twin-analysis phenotypes, the mean absolute difference between twins and between non-twins (inputs to the MAE ratio in Supp. Fig. 3). Aggregate values only.

## README
- **File**: [README.md](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/README.md)
- **Purpose**: Software versions, usage examples, data sources, licence.
- **Known issues**: example commands for the main and sample-size analyses are swapped (D13); Python 3.11.3 vs paper's 3.7 (D10); licence wording (D19); links to the twin and simulation scripts point to `main` rather than a commit.
