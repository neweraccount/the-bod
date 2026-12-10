# Preprocessing

## Functional connectomes (all datasets; Methods p. 10)
1. Motion correction.
2. In BioImage Suite: regression of linear and quadratic drifts, mean cerebrospinal fluid, mean white matter and mean global signal; a 24-parameter motion model (six rigid-body parameters, six temporal derivatives, and the squares of these terms).
3. Temporal smoothing with a Gaussian filter (approximate cutoff frequency 0.12 Hz) and grey-matter masking in common space.
4. Parcellation with the Shen 268-node atlas.
5. Connectivity: correlation of each pair of node time series, then Fisher transform.

**Exclusions**: poor data quality, missing nodes from incomplete brain coverage, high motion (>0.2 mm mean frame-wise displacement), or missing phenotype data.

## Structural connectomes (HCPD only; Methods p. 12)
1. Correction for susceptibility artefacts.
2. Reconstruction in DSI-studio with generalized q-sampling imaging.
3. Automatic fibre tracking to build connectomes on the Shen 268-node atlas.

## Analysis-time processing (inside the prediction pipeline)
- Covariates: mean FD, sex, and age (age not regressed when predicting age); regressed within folds in the gold standard. See `../logic/solution/pipeline.md`.
- Site harmonisation: ComBat within folds (ABCD, HBN, HCPD).
- Feature selection: top 5% of edges by correlation p-value, within folds.

Not specified in paper: software versions of BioImage Suite and DSI-studio; scan-length harmonisation across datasets (the paper notes scan lengths differ, p. 10).
