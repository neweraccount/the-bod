# Discrepancies: paper text vs its own figures and Source Data, paper vs code, code vs its own documentation

Compiled by the ARA compiler while cross-checking the PDF (`paper.pdf`, version of record), the JATS full text, the Supplementary Information (MOESM1), the Peer Review File (MOESM2), the Source Data workbook (MOESM4, byte-identical to `data/source_data.xlsx` in the repo) and the code at commit `0980c685342131b34958c3f00cdc3f6512de84ac`.

Rules followed: the paper's sentence is reported as the paper's; the Source Data or code value is reported as computed or read; neither is asserted to be "correct". Source Data values come from `source_data_check.md` (ARA-computed with `source_data_check.py`). Page numbers refer to `paper.pdf`.

Severity: **material** = could change a number or a statement a reader would reuse; **minor** = labelling, cross-reference or documentation slip.

## A. Paper text vs its own Source Data / figures

### D01: Range of feature-leakage inflation across datasets (material)
- **Paper** (Results "Evaluation of performance in additional datasets", p. 4): «Feature leakage had varying effects based on the dataset and phenotype (Δr = 0.03–0.52, Δq2 = 0.01–0.47).»
- **Same paper, Sensitivity analyses** (p. 6): «ridge regression (Δr = 0.02–0.52, Δq2 = 0.02–0.47)».
- **Source Data** (sheet `figure_s1`, ridge, median over 100 seeds; `source_data_check.md` lines 105 and 166): Δr 0.022–0.523, Δq² 0.021–0.472 over the 12 dataset × phenotype cells. Excluding HCPD gives the same range (lines 120, 181); the minimum Δr is HBN age.
- **Status**: the two sentences of the paper disagree with each other at the lower bound; the Sensitivity sentence matches the Source Data after rounding.

### D02: Range of 20% subject-leakage inflation across datasets (material)
- **Paper** (p. 4): «Subject leakage (20%) also inflated performance across all datasets and phenotypes (Δr = 0.06–0.29, Δq2 = 0.03–0.24).»
- **Same paper**: the HCPD section gives age «(Δr = 0.04, Δq2 = 0.07)» (p. 3), and the Sensitivity section gives «ridge regression (Δr = 0.04–0.29, Δq2 = 0.03–0.24)» (p. 6).
- **Source Data** (line 111): Δr 0.039–0.291 (HCPD age is the minimum); excluding HCPD, 0.044–0.291 (line 126).
- **Status**: the lower bound 0.06 is not reproduced by any subset of the Source Data computed here; the Sensitivity sentence matches.

### D03: Single-iteration vs multiple-iteration ranges, leaky site correction in ABCD matrix reasoning, N = 400 (material)
- **Paper** (Results "Effect of sample size", p. 5): «leaky site correction (Δrmultiple = −0.11–0.03 vs. Δrsingle = –0.06–0.01)».
- **Source Data**: single-run Δr (sheet `figure_9`) −0.108 to 0.027 (`source_data_check.md` line 817); median-over-10-seeds Δr (sheet `figure_s9`) −0.064 to 0.007 (line 1026).
- **Status**: the paper's two ranges match the Source Data with the labels swapped. As printed, the sentence would contradict the paragraph's own conclusion that taking the median «resulted in a slightly smaller range of Δr values for all forms of leakage». In the same sentence the single-iteration feature-leakage range is «0.10–0.71» while the Source Data minimum is 0.094 (line 813).

### D04: Number of folds in the ABCD twin analysis (material)
- **Paper text** (p. 4): «we performed 100 iterations of 5-fold cross-validation for all three phenotypes and model types».
- **Fig. 6 caption** (p. 4): «100 iterations of 20-fold cross-validation».
- **Code**: `family_analysis/run_twin_analysis.py:61` «k = 20  # folds of cross-validation».
- **Status**: text vs caption conflict; the code agrees with the caption. The Source Data cannot resolve it (it holds only r per seed).

### D05: PNC sample size (minor)
- **Paper** Results intro (p. 2): «Philadelphia Neurodevelopmental Cohort (PNC) Dataset25,26 (N = 1119–1126)».
- **Paper** Methods (p. 10) for attention problems: «1104 participants had this measure available», and "Effect of sample size" (p. 5): «PNC: N = 1104–1126».
- **Status**: internal inconsistency in the lower bound.

### D06: Wrong supplementary cross-reference for the structural-connectome q² figure (minor)
- **Paper** (Sensitivity analyses, p. 6): «(Fig. 10 and Supplementary Fig. 11)».
- **Fig. 10 caption**: «See also Supplementary Fig. 14». Supplementary Fig. 11 is CPM with r; Supplementary Fig. 14 is the DTI q² figure.

### D07: Number of pipelines in the coefficient-similarity matrices (minor)
- **Paper** (p. 5): «We also compared the coefficients for each pair of 11 analysis pipelines (Supplementary Fig. 7)».
- **Supplementary Fig. 7 caption**: «For each pair of the 13 pipelines».
- **Figure and Source Data** (sheet `figure_s7`): 11 × 11 matrices.

### D08: Dataset list in the sample-size Methods (minor)
- **Paper** (Methods "Sample size", p. 12): «we randomly sampled without replacement N = 100, 200, 300, and 400 participants from ABCD, HBN, HCPD, and HBN».
- **Code** `leakage_sample_size.py:78` «dataset_names = ['hbn', 'hcpd', 'pnc', 'abcd']», and Fig. 9 has a PNC row.
- **Status**: PNC is missing from the sentence and HBN is listed twice.

### D18: "ABCD was least affected by leaky feature selection" (material for anyone generalising across phenotypes)
- **Paper** (p. 4): «The dataset with the largest sample size (ABCD), was least affected by leaky feature selection».
- **Source Data** (line 90, Δr by dataset/phenotype): ABCD 0.044 (age), 0.064 (AP), 0.032 (MR); HBN 0.022 (age); HCPD 0.031 (age).
- **Status**: true for attention problems and matrix reasoning, and for the pooled picture, but not for age, where HBN and HCPD inflate less than ABCD. Reported, not adjudicated.

### D20: Supplementary Fig. 8 colour legend (minor)
- **Caption**: «black (gold standard)»; the figure draws no gold-standard box (it is the reference of every box).

## B. Paper vs code

### D09: Intercept in covariate regression (minor to material)
- **Paper** (Methods, p. 11): «covariates C of size [N x (k + 1)], which includes an intercept term».
- **Code**: `run_leakage.py:147-148` builds C from the covariate columns only («covar_keys = [k for k in all_keys if ((k!=pheno) and (k!='site') and (k!='family_id'))]», «C_all = np.array(datasets[train_dataset]['behav'][covar_keys])»); no column of ones is added before the OLS fits at lines 187 and 244.
- **Status**: the code regresses without an explicit intercept. Whether the stored connectivity features are centred upstream cannot be checked (the `.mat` inputs are not shared).

### D10: Python version (minor)
- **Paper** (Code availability, p. 13): «Python 3.7 was used to analyze the data, and additional packages included numpy 1.24.367, pandas 2.0.368, scikit-learn 1.2.227, and scipy 1.10.169» (the trailing digits 67, 68, 27, 69 are reference superscripts: numpy 1.24.3, pandas 2.0.3, scikit-learn 1.2.2, scipy 1.10.1).
- **Repo** `README.md:7`: «the code was specifically developed and tested with Linux verison 8.8, Python 3.11.3».
- *ARA interpretation*: numpy 1.24, pandas 2.0 and scikit-learn 1.2 do not support Python 3.7 according to their own release requirements, so the README's 3.11.3 is the more plausible combination. Not verified against the authors' environment.

### D11: Pinned `run_leakage.py` does not parse (material for reproduction)
- **Code** `run_leakage.py:135`: «skip if file exists already» is a bare (uncommented) line, so `python run_leakage.py` stops with a SyntaxError before running. Lines 136-138 hold the intended check. The paper does not mention it; it is a code-only defect at the pinned commit.

### D12: "Random fractions" of single-member families in the family simulation (material for that analysis)
- **SI** (MOESM1 p. 4): «we started with only families with multiple individuals, and then we added in random fractions of the participants without family members».
- **Code** `family_analysis/run_family_leakage_simulation.py:116-118`: «n_single_sample = int(np.round(n_multi*(1/perc_family-1)))», «np.random.seed(seed)», «shuffle_idx = np.random.permutation(n_single_sample)»; lines 121-125 then index the single-member arrays with `shuffle_idx[:n_single_sample]`.
- **Status**: a permutation of `range(n_single_sample)` always selects the first `n_single_sample` single-member participants in file order; the seed changes only their order (and the CV split). The selected set is therefore the same for every seed at a given percentage, not a random fraction.

### D14: Z-scoring pipelines removed from the paper but present in code and Source Data (minor; context for C12)
- **Paper** (Methods, p. 11): phenotype standardisation «was not investigated in this work because it is insensitive to the most common evaluation metrics».
- **Peer Review File** (MOESM2 p. 8): «We have followed your suggestion of removing leaky z-scoring from the paper».
- **Code**: `run_leakage.py:43` lists «'gold', 'gold_zscore', 'leak_zscore',» as choices; lines 177-182 and 234-237 implement them.
- **Source Data**: sheets `figure_10`, `figure_s10`, `figure_s11` (and the sample-size sheets) still contain `gold_zscore` / `leak_zscore` rows; `make_plots.ipynb` drops them before plotting («# NEW: drop z-score», raw notebook lines 1042, 3487, 3894).

### D17: What the leaky feature-selection pipeline selects on (detail the paper does not state)
- **Paper** (Methods, p. 11): «we selected the top 5% of features in the entire dataset, and then evaluated the performance using 5-fold cross-validation».
- **Code**: `run_leakage.py:168-172` selects features on the raw whole-dataset matrix before any covariate regression or ComBat («r = r_regression(X, y)»); the within-fold covariate regression (lines 240-249) and ComBat (lines 252-266) are still applied before model fitting. The gold standard selects features after the within-fold adjustments (lines 272-275).
- **Status**: consistent with the paper's wording, but the leaky pipeline differs from the gold standard in two ways (test data used, and selection on covariate-unadjusted features). *ARA interpretation*: this second difference is one candidate reason why leaky-feature-selection coefficients resemble the no-covariate-regression coefficients (Supplementary Fig. 7); the paper's own explanation is «covariates contributing to brain-behavior associations in the entire dataset» (p. 5).

### D21: Inner-CV comment in `run_leakage.py` (minor)
- **Code** `run_leakage.py:278-279`: «if train_dataset=='abcd':  # split-half if ABCD and SVR» / «inner_cv = KFold(n_splits=2, ...)». The condition applies to every model, not only SVR. This matches the paper («only two nested folds were used in ABCD to reduce computation time», p. 11); only the comment is misleading.

### D22: Inner CV in the sample-size analysis (detail)
- **Code** `leakage_sample_size.py:294`: «inner_cv = KFold(n_splits=k, shuffle=True, random_state=kfold_seed)», i.e. 5 inner folds for every dataset including ABCD subsamples. The paper does not state the inner-fold count for this analysis.

### D23: Family-wise resampling can cut the last family (detail)
- **Code** `leakage_sample_size.py:136-139` (ABCD) and `:145-148` (HCPD) append whole families in shuffled order and then truncate with «dataset_resample_idx = idx_by_family[:resample_size]», so the last family added can be split. The paper says «data were resampled by family, not by individual, to keep approximately the same proportion of related participants» (p. 12); the word "approximately" covers this.

### D24: Site filters in the family analyses (detail not in the paper)
- `family_analysis/run_twin_analysis.py:104-112` keeps all twins if every site has ≥5 twins, otherwise drops sites with <6; `family_analysis/run_family_leakage_simulation.py:129-131` keeps «only ... sites with at least 10 participants». Neither filter is described in the paper or SI.

### D25: Family-leakage range at N = 100, ABCD matrix reasoning (minor)
- **Paper** (p. 5): «Δr for family leakage ranged from −0.34 to 0.25 for N = 100».
- **Source Data** (sheet `figure_9`; `source_data_check.md` line 802): −0.350 to 0.250.
- **Status**: the lower bound differs by 0.01 beyond rounding.

## C. Code vs its own documentation

### D13: README example commands are swapped (minor)
- `README.md:22-27` ("Main leakage analysis", which names `run_leakage.py`) shows «python leakage_sample_size.py --leakage_type leak_feature --resample_size 200 --resample_seed 0»; `README.md:33-38` ("Sample size analysis", which names `leakage_sample_size.py`) shows «python run_leakage.py --leakage_type leak_feature --model_type ridge». The argument descriptions are swapped with them.

### D15: Plotting input file (minor)
- **Paper** (Code availability, p. 13): plots are re-created «based on a processed.csv file of the results from our scripts».
- **Notebook** `make_plots.ipynb` (raw line 134): «github_file_link = 'https://github.com/mattrosenblatt7/leakage_neuroimaging/raw/main/data/source_data.xlsx'». No `processed.csv` exists at the pinned commit.

### D16: Notebook section header (minor)
- `make_plots.ipynb` (raw line 3456): «# Supplementary Figures 10 and 12», but the cell switches between SVR (`figure_s10`) and CPM (`figure_s11`) and so produces Supplementary Figs. 10–13.

### D19: Repository licence wording (minor)
- `README.md:3`: «The following code and data are for non-commercial and academic purposes only.»; `README.md:85`: «This code is covered under the MIT License.» The MIT licence has no non-commercial restriction. No LICENSE file exists at the pinned commit.

## D. Checked and consistent (for the record)
- HCPD gold-standard medians and every HCPD Δr / Δq² quoted on pp. 2–3 match the Source Data after rounding (`source_data_check.md` Figs. 2–5 sections).
- Coefficient (r_coef) and subnetwork (r_spearman,network) ranges on p. 5 match (lines 519–562).
- SVR, CPM and ridge gold-standard ranges and SVR/CPM leakage ranges in the Sensitivity analyses (p. 6) match (lines 189–327).
- Structural-connectome values (p. 6) match within rounding (lines 329–397); the feature-leakage Δr minimum is 0.075 against «0.07».
- Twin Δr (p. 4: «Δr = 0.04 for age and Δr = 0.02 matrix reasoning and attention problems»): Source Data 0.044, 0.021 and 0.015 (lines 411–413); matrix reasoning is at the rounding boundary.
- Supplementary Fig. 2 caption «In all cases, the median performance was higher for twin leakage»: all 28 deltas are positive (smallest 0.001, random forest).
- ABCD matrix-reasoning sample-size ranges on p. 5 for site correction (N = 100: −0.132 to 0.062; N = 400: −0.108 to 0.027) and family leakage at N = 400 (−0.118 to 0.129) match Fig. 9 Source Data after rounding; see D25 for family leakage at N = 100.
