# Pipeline: gold standard and leaky variants

This file reconstructs the evaluation pipeline from the paper's Methods (pp. 10–12) and Fig. 1, and checks each step against the code at the pinned commit. Code links point to `run_leakage.py` at commit 0980c68.

## Mathematical formulation

**ComBat site correction** (Eq. 1), for feature $v$, site $i$, scan $j$:

$$x^{\text{adjusted}}_{i,j,v} = \frac{x_{i,j,v} - \hat\alpha_v - \gamma^*_{i,v}}{\delta^*_{i,v}} + \hat\alpha_v$$

Leaky: $\alpha_v, \gamma_{i,v}, \delta_{i,v}$ estimated on all participants. Gold standard: estimated in the training fold and applied to the test fold.

**Covariate regression, leaky** (Eqs. 2–3), $X$ is $N\times p$, $C$ is $N\times(k+1)$:

$$\hat\beta = (C^\top C)^{-1} C^\top X, \qquad X_{\text{adjusted}} = X - C\hat\beta$$

**Covariate regression, within folds** (Eqs. 4–6):

$$\hat\beta_{\text{train}} = (C_{\text{train}}^\top C_{\text{train}})^{-1} C_{\text{train}}^\top X_{\text{train}}, \quad X_{\text{train,adj}} = X_{\text{train}} - C_{\text{train}}\hat\beta_{\text{train}}, \quad X_{\text{test,adj}} = X_{\text{test}} - C_{\text{test}}\hat\beta_{\text{train}}$$

**q²** (Eq. 7): $q^2 = 1 - \sum (y - y_{\text{pred}})^2 / \sum (y - \bar y)^2$, computed on predictions concatenated over the five test folds.

## Pseudocode (gold standard, one seed)

```
input: connectomes X (N participants x E edges), phenotype y, covariates C, site s, family f, seed
folds = KFold(5, shuffle, seed) over unique family IDs (ABCD, HCPD) or participants (HBN, PNC)
for each outer fold:
    regress C out of X_train (OLS fit on train), apply the same beta to X_test        # Eqs. 4-6
    if dataset has site: ComBat fit on X_train by site, apply estimates to X_test     # Eq. 1
    select edges whose Pearson-r p-value is in the lowest 5% (training fold only)
    grid-search ridge alpha in 10^{-3..3} with inner KFold (5 folds; 2 in ABCD), scored by Pearson r
    predict the test fold
r, q2 = metrics on concatenated predictions
repeat for seeds 0..99; report the median
```

Note: the number of edges is not stated in the paper; the Shen atlas has 268 nodes (ARA interpretation: the number of unique edges follows from that, but it is not reported and is not used here).

## Leaky and alternative variants (one change each)

| Variant | Change from gold standard | Code |
|---|---|---|
| Feature leakage | Top 5% of edges chosen once on all participants (before covariate regression and ComBat in the code; D17), used in every fold | [run_leakage.py:168-172](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L168-L172), [:269-270](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L269-L270) |
| Leaky site correction | ComBat fit on all participants before splitting; no within-fold ComBat | [:191-197](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L191-L197), [:252-254](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L252-L254) |
| Leaky covariate regression | OLS on all participants before splitting (Eqs. 2–3); no within-fold regression | [:185-188](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L185-L188), [:240](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L240) |
| Family leakage | Folds split by participant instead of family (ABCD, HCPD only) | [:200-206](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L200-L206) |
| Subject leakage 5/10/20% | Duplicate a random 5/10/20% of participants (`random.seed(seed)`) before splitting; splits by row | [:153-165](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L153-L165) |
| No covariate regression | Skip within-fold covariate regression | [:240](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L240) |
| No site correction | Skip within-fold ComBat | [:252-253](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L252-L253) |
| No site or covariate correction | Skip both | [:240](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L240), [:252-253](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L252-L253) |
| Leaky z-scoring (code only; dropped from paper) | Standardise y on all participants (`leak_zscore`) vs within folds (`gold_zscore`) | [:177-182](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L177-L182), [:233-237](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L233-L237) |

## Models (sensitivity analyses)

- **Ridge** (primary): `GridSearchCV(Ridge(), alpha=logspace(-3,3,7))` — [:306-312](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L306-L312).
- **SVR**: RBF kernel, grid over C = 10^{-3..3} — [:283-289](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L283-L289). The paper gives the C grid in Methods (p. 12).
- **CPM**: positive minus negative selected-edge sums, then `LinearRegression` — [:290-305](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L290-L305).
- **Random forest** (twin analysis only): 10 trees, grid over max depth 3, 5, 7, 9 (SI p. 3) — [family_analysis/run_twin_analysis.py:211-213](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/family_analysis/run_twin_analysis.py#L211-L213).
- Inner CV: 2 folds in ABCD, otherwise 5 — [:278-281](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L278-L281). The code comment says «split-half if ABCD and SVR» but the condition is ABCD only (D21).
- Scoring for the inner grid search: Pearson r via `make_scorer` — [:70-72](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L70-L72).

## Paper–code differences relevant to the pipeline

- The paper's covariate matrix «includes an intercept term»; the code builds `C_all` from the covariate columns with no constant column (D09; [:147-148](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L147-L148)).
- Leaky feature selection is computed on unadjusted connectomes (no covariate regression or ComBat applied yet), while the gold standard selects on adjusted training data (D17).
- The script as committed does not run: line 135 is a bare `skip if file exists already` (D11).
