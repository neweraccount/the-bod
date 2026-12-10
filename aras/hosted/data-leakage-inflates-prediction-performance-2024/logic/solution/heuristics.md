# Heuristics (practical recommendations stated in the paper)

## H01: Run many repetitions of k-fold cross-validation and report the median
- **Rationale**: Single runs at small N give leakage effects that vary widely in both directions; the median over 10 seeds narrowed the spread (Supp. Fig. 9). «This example underscores the benefits of performing many (≥100) iterations of k-fold cross-validation28,46.» (p. 9)
- **Sensitivity**: high at small N (C07)
- **Bounds**: ≥100 iterations recommended; 100 seeds used for full datasets, 10 per resample at N ≤ 400.
- **Code ref**: [run_leakage.py:50-53](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L50-L53)
- **Source**: Discussion, p. 9

## H02: Fit every data-dependent preprocessing step inside the training fold
- **Rationale**: Covariate regression, ComBat and feature selection fit on pooled data either inflate (feature selection) or deflate (covariate regression) performance. Fit on training data and apply to test data.
- **Sensitivity**: high for feature selection; medium for covariate regression; low for ComBat in harmonised single studies (C01, C03, C04)
- **Bounds**: Not specified in paper
- **Code ref**: [run_leakage.py:239-275](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L239-L275)
- **Source**: Methods pp. 11–12

## H03: Split folds by family when relatives are present
- **Rationale**: Family leakage was negligible in full datasets but inflated performance in a twin-only subset and in a simulation tended to grow, slightly and not monotonically, with the share of multi-member families (C05).
- **Sensitivity**: depends on the share of related participants
- **Bounds**: Not specified in paper
- **Code ref**: [run_leakage.py:200-226](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L200-L226)
- **Source**: Methods p. 12; Results p. 4

## H04: Plan the analysis in advance and use well-maintained packages
- **Rationale**: «As one tries more pipelines, especially if searching for a significant result (i.e., p-hacking), leakage is more likely to occur.» Tested packages such as scikit-learn's k-fold cross-validation avoid errors in hand-written code.
- **Sensitivity**: Not specified in paper
- **Bounds**: Not specified in paper
- **Code ref**: Not specified
- **Source**: Discussion, p. 9

## H05: Share code (and preprocessed data where possible), use model information sheets, and use a lockbox or external validation
- **Rationale**: External reviewers can check shared code for leakage; a lockbox or external dataset keeps a clearer separation between training and test data.
- **Sensitivity**: Not specified in paper
- **Bounds**: Model information sheets are hard to verify when data cannot be shared (p. 9).
- **Code ref**: Not specified
- **Source**: Discussion, p. 9

## H06: Be sceptical of surprising results
- **Rationale**: «if a machine learning pipeline leads to a surprising result, the code should be scrutinized by asking a collaborator to view one’s code or repeat the analyses on synthetic data»; cross-disciplinary collaboration between domain and machine-learning experts also helps (p. 9).
- **Sensitivity**: Not specified in paper
- **Bounds**: Not specified in paper
- **Code ref**: Not specified
- **Source**: Discussion, p. 9
