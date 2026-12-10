# Experiments

Declarative descriptions of the analyses in the paper. No exact results here; they are in `evidence/`. Every analysis is a repeated cross-validation comparison of a leaky (or alternative) pipeline against the gold-standard pipeline on the same data; the pipelines are defined in `logic/solution/pipeline.md` and the datasets in `data/dataset.md`. Code entries point to `src/artifacts.md`.

## E01: Leakage benchmark in HCPD functional connectomes (main dataset)
- **Verifies**: C01, C02, C03, C04, C05, C06, C11
- **Evidence**: evidence/figures/figure2.md, evidence/figures/figure3.md, evidence/figures/figure4.md, evidence/figures/figure5.md, evidence/figures/supp_figure1.md
- **Run**: `run_leakage.py` with `--model_type ridge` and each `--leakage_type` (src/artifacts.md, "Main leakage analysis"); plots from `make_plots.ipynb` sections "Figures 2-5" and "Supplementary Figures 1, 5, 6"
- **Setup**:
  - Model: ridge regression on the top 5% of edges, L2 penalty α chosen from 10^{−3…3} by nested 5-fold grid search scored with Pearson r
  - Hardware: Not specified in paper (the README says the analysis is «likely not practical to run on a personal computer»)
  - Dataset: HCPD resting-state functional connectomes, Shen 268-node atlas, N = 424–605 depending on phenotype; phenotypes age, attention problems (CBCL), matrix reasoning (WISC-V)
  - System: Python with scikit-learn, neuroCombat (src/environment.md)
- **Procedure**:
  1. Build the gold standard: family-aware 5-fold split; within each training fold regress covariates (mean FD, sex, age unless age is the target), fit ComBat for site, select the top 5% of edges by correlation p-value, tune α, fit; apply all fitted transforms to the test fold.
  2. Build the three non-leaky variants (no covariate regression, no site correction, neither) and the leaky variants (feature selection, site correction or covariate regression on the whole dataset; family-ignorant splits; 5/10/20% duplicated participants).
  3. Repeat each pipeline for 100 cross-validation seeds; concatenate test-fold predictions per seed.
  4. Compute Pearson r and q² per seed; compare each pipeline's distribution and median with the gold standard.
- **Metrics**: Pearson r between observed and predicted phenotype; q² = 1 − Σ(y − ŷ)²/Σ(y − ȳ)²; Δ = median(pipeline) − median(gold standard)
- **Expected outcome**:
  - Leaky feature selection and subject leakage give higher r and q² than the gold standard, more so for attention problems than for age
  - Leaky covariate regression gives lower r and q² than the gold standard
  - Leaky site correction and family leakage give performance close to the gold standard
  - Omitting covariate regression raises r, with mixed effects on q²
- **Baselines**: gold-standard pipeline (within-fold covariate regression, ComBat and feature selection; family-aware splits)
- **Dependencies**: none

## E02: Same benchmark in ABCD, HBN and PNC
- **Verifies**: C01, C02, C03, C04, C05, C06, C09, C11
- **Evidence**: evidence/figures/supp_figure5.md, evidence/figures/supp_figure6.md, evidence/figures/figure7.md
- **Run**: `run_leakage.py --model_type ridge` (all datasets loop, src/artifacts.md "Main leakage analysis"); `make_plots.ipynb` sections "Figure 7" and "Supplementary Figures 1, 5, 6"
- **Setup**:
  - Model: as E01; inner grid search uses 2 folds in ABCD and 5 elsewhere
  - Hardware: Not specified in paper
  - Dataset: ABCD (N = 7822–7969, 21 sites, families), HBN (N = 1024–1201, 4 sites, no family information), PNC (N = 1104–1126, no site or family information)
  - System: as E01
- **Procedure**:
  1. Run every pipeline that the dataset's fields allow (site pipelines need a site field; family leakage needs family IDs).
  2. 100 seeds of 5-fold cross-validation per pipeline, dataset and phenotype.
  3. Pool per-seed Δr and Δq² over all datasets and phenotypes and rank pipelines by median Δ (Fig. 7).
- **Metrics**: as E01
- **Expected outcome**:
  - The ordering of leakage effects seen in HCPD recurs in the other datasets
  - Feature-leakage inflation is smallest in the largest dataset (ABCD)
- **Baselines**: gold standard per dataset
- **Dependencies**: E01

## E03: Twin/family leakage in the ABCD twin subset
- **Verifies**: C05, C06
- **Evidence**: evidence/figures/figure6.md, evidence/figures/supp_figure2.md, evidence/figures/supp_figure3.md
- **Run**: `family_analysis/run_twin_analysis.py --pheno <pheno> --seed <seed>` (src/artifacts.md "Twin analysis"); phenotype similarity from `data/pheno_similarity.csv`; plots in `make_plots.ipynb` sections "Figure 6" and "Supplementary Figures 2-3"
- **Setup**:
  - Model: ridge, RBF-kernel SVR, CPM and random forest (10 trees, max depth searched over 3/5/7/9), each with 5% feature selection and 5-fold inner grid search
  - Hardware: Not specified in paper
  - Dataset: ABCD restricted to complete twin pairs (563 pairs, 1126 participants); phenotypes age, attention problems, matrix reasoning plus CBCL Anxious/Depressed, Aggressive, Internalizing and Externalizing raw scores
  - System: as E01
- **Procedure**:
  1. For each seed, split the twins either by family (both twins in the same fold) or by individual (twin leakage).
  2. Fit each model with within-fold covariate regression, ComBat and feature selection; repeat for 100 seeds.
  3. Compare median r between the two splitting schemes per model and phenotype.
  4. Compute each phenotype's twin similarity (ratio of mean absolute difference within twin pairs to that with non-twins) and relate it to the leakage effect.
- **Metrics**: Pearson r; Δr between twin-leakage and family-aware splits; MAE ratio
- **Expected outcome**:
  - Twin leakage raises median r relative to family-aware splitting, more than family leakage does in the full dataset
  - The effect differs by model; more similar phenotypes do not necessarily show larger effects
- **Baselines**: family-aware splitting of the same twin subset
- **Dependencies**: E01, E02
- **Note**: the number of outer folds is reported as 5 in the text and 20 in the Fig. 6 caption; the code uses 20 (evidence/results/discrepancies.md, D04).

## E04: Simulation varying the share of participants with relatives (ABCD)
- **Verifies**: C05
- **Evidence**: evidence/figures/supp_figure4.md
- **Run**: `family_analysis/run_family_leakage_simulation.py --pheno <pheno> --seed <seed>` (src/artifacts.md "Family-percentage simulation"); plot in `make_plots.ipynb` section "Supplementary Figure 4"
- **Setup**:
  - Model: ridge with 5% feature selection, 2-fold inner grid search
  - Hardware: Not specified in paper
  - Dataset: ABCD; all participants from multi-member families plus a varying number of single-member participants so that multi-member families make up 30–100% of the subsample; sites with fewer than 10 participants dropped
  - System: as E01
- **Procedure**:
  1. For each target percentage, build the subsample and run family-aware and family-ignorant 5-fold cross-validation.
  2. Repeat for 100 seeds; summarise medians and 2.5/97.5 percentiles.
- **Metrics**: Pearson r; difference between family-ignorant and family-aware medians
- **Expected outcome**:
  - The family-leakage effect tends to grow with the share of multi-member families but stays small
- **Baselines**: family-aware splitting at the same percentage
- **Dependencies**: E03
- **Note**: the code selects the same single-member participants for every seed (evidence/results/discrepancies.md, D12).

## E05: Sensitivity to model class (SVR, CPM)
- **Verifies**: C01, C02, C03, C10
- **Evidence**: evidence/figures/supp_figure10.md, evidence/figures/supp_figure11.md, evidence/figures/supp_figure12.md, evidence/figures/supp_figure13.md
- **Run**: `run_leakage.py --model_type svr` and `--model_type cpm` for every `--leakage_type` (src/artifacts.md "Main leakage analysis"); plots in `make_plots.ipynb` section "Supplementary Figures 10 and 12" (which produces Supplementary Figs. 10–13)
- **Setup**:
  - Model: SVR with RBF kernel, C from 10^{−3…3} by nested grid search; CPM = sum of positively minus negatively correlated selected edges, then univariate linear regression
  - Hardware: Not specified in paper
  - Dataset: ABCD, HBN, HCPD, PNC functional connectomes, three phenotypes
  - System: as E01
- **Procedure**:
  1. Repeat E01/E02 with SVR and with CPM in place of ridge (same 5% feature selection and pipelines).
  2. Compare the range of Δr and Δq² per leakage type with ridge.
- **Metrics**: Pearson r, q², Δ vs gold standard
- **Expected outcome**:
  - Similar ordering of leakage types to ridge
  - CPM less affected by feature leakage than ridge and SVR; SVR most affected by subject leakage
- **Baselines**: gold standard with the same model; ridge results from E01/E02
- **Dependencies**: E01, E02

## E06: Sensitivity to connectome type (HCPD structural connectomes)
- **Verifies**: C01, C02, C03, C10
- **Evidence**: evidence/figures/figure10.md, evidence/figures/supp_figure14.md
- **Run**: `run_leakage.py --dti 1 --model_type ridge` for every `--leakage_type` (src/artifacts.md "Main leakage analysis"); plots in `make_plots.ipynb` sections "Figure 10" and "Supplementary Figure 14"
- **Setup**:
  - Model: ridge as in E01
  - Hardware: Not specified in paper
  - Dataset: HCPD diffusion data, 635 participants; susceptibility-corrected, reconstructed with generalized q-sampling imaging in DSI Studio, automatic fiber tracking to the Shen 268-node atlas
  - System: as E01
- **Procedure**:
  1. Repeat the HCPD benchmark (E01) on structural connectomes, 100 seeds of 5-fold cross-validation.
- **Metrics**: Pearson r, q², Δ vs gold standard
- **Expected outcome**:
  - Feature and subject leakage inflate performance most; leaky covariate regression has a smaller effect than in functional connectomes
- **Baselines**: gold standard on structural connectomes
- **Dependencies**: E01

## E07: Leakage effects at small sample sizes (single cross-validation runs)
- **Verifies**: C01, C02, C07, C09
- **Evidence**: evidence/figures/figure9.md
- **Run**: `leakage_sample_size.py --leakage_type <type> --resample_size <100|200|300|400> --resample_seed <0-9>` (src/artifacts.md "Sample-size analysis"); plot in `make_plots.ipynb` section "Figure 9"
- **Setup**:
  - Model: ridge with 5% feature selection, 5-fold inner grid search
  - Hardware: Not specified in paper
  - Dataset: subsamples of N = 100, 200, 300, 400 from ABCD (four largest sites only, N = 2436, resampled by family), HBN, HCPD (resampled by family) and PNC
  - System: as E01
- **Procedure**:
  1. For each dataset, size and leakage type, draw 10 subsamples without replacement.
  2. For each subsample, run 10 seeds of 5-fold cross-validation for the gold standard and the leaky pipeline (leaky feature selection, leaky site correction, leaky covariate regression, family leakage, 20% subject leakage).
  3. Record Δr = r_leaky − r_gold for each single 5-fold run.
- **Metrics**: Δr per evaluation; its spread across resamples and seeds
- **Expected outcome**:
  - The spread of Δr is larger at N = 100 than at N = 400
  - Feature and subject leakage stay positive at every size
- **Baselines**: gold standard on the same subsample and seed
- **Dependencies**: E01, E02

## E08: Median over repeated cross-validation at small sample sizes
- **Verifies**: C07
- **Evidence**: evidence/figures/supp_figure9.md
- **Run**: same runs as E07 (`leakage_sample_size.py`); plot in `make_plots.ipynb` section "Supplementary Figure 9"
- **Setup**:
  - Model: as E07
  - Hardware: Not specified in paper
  - Dataset: as E07
  - System: as E01
- **Procedure**:
  1. For each subsample, take the median r over the 10 cross-validation seeds for both pipelines.
  2. Compute Δr of the medians and compare its spread with the single-run Δr of E07.
- **Metrics**: Δr of medians over 10 seeds
- **Expected outcome**:
  - Taking the median narrows the spread of Δr, more for site, covariate and family leakage than for feature and subject leakage
- **Baselines**: single-run Δr from E07
- **Dependencies**: E07

## E09: Effect of leakage on model coefficients and selected networks
- **Verifies**: C08, C11
- **Evidence**: evidence/figures/figure8.md, evidence/figures/supp_figure7.md, evidence/figures/supp_figure8.md
- **Run**: coefficients saved by `run_leakage.py` (ridge only, `coef=np.mean(coef_all, axis=1)`); plots in `make_plots.ipynb` sections "Figure 8", "Supplementary Figure 7", "Supplementary Figure 8"
- **Setup**:
  - Model: ridge (E01/E02 runs)
  - Hardware: Not specified in paper
  - Dataset: all four functional-connectome datasets
  - System: as E01
- **Procedure**:
  1. Average each pipeline's coefficients over the 5 folds of a seed.
  2. Correlate them with the gold-standard coefficients of the same seed (r_coef), and between every pair of pipelines (Supp. Fig. 7).
  3. Count selected edges in each of 55 subnetworks (pairs of 10 canonical networks), adjust for subnetwork size, and rank-correlate with the gold standard (Supp. Fig. 8).
- **Metrics**: r_coef; Spearman rank correlation of subnetwork feature counts
- **Expected outcome**:
  - Leaky feature selection and omitting covariate regression give the least similar coefficients; site and covariate leakage the most similar
- **Baselines**: gold-standard coefficients
- **Dependencies**: E01, E02

## E10: Leaky phenotype standardisation (z-scoring) — dropped from the paper
- **Verifies**: C12
- **Evidence**: evidence/results/source_data_check.md, evidence/results/discrepancies.md
- **Run**: `run_leakage.py --leakage_type leak_zscore` and `--leakage_type gold_zscore` (src/artifacts.md "Main leakage analysis"); the rows remain in the Source Data sheets but `make_plots.ipynb` drops them before plotting
- **Setup**:
  - Model: ridge, SVR, CPM (rows present for SVR, CPM and the structural-connectome ridge runs)
  - Hardware: Not specified in paper
  - Dataset: the four functional-connectome datasets and HCPD structural connectomes
  - System: as E01
- **Procedure**:
  1. Z-score the phenotype on the whole dataset (leaky) or within each training fold, applying training statistics to the test fold (non-leaky).
  2. Run 100 seeds of 5-fold cross-validation and compute r and q².
  3. After review, drop the analysis from the paper because r and q² cannot register this leak.
- **Metrics**: Pearson r, q²
- **Expected outcome**:
  - For models whose predictions rescale with the target (ridge, CPM), leaky z-scoring leaves r and q² unchanged
- **Baselines**: gold standard
- **Dependencies**: E01
