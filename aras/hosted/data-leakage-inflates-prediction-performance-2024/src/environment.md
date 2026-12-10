# Environment

## Code
- **Repository**: https://github.com/mattrosenblatt7/leakage_neuroimaging at commit `0980c685342131b34958c3f00cdc3f6512de84ac` (archived as Zenodo 10.5281/zenodo.10570213, ref. 66).
- **Licence**: README says both «non-commercial and academic purposes only» ([README.md:3](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/README.md#L3)) and «MIT License» ([README.md:85](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/README.md#L85)); no LICENSE file (D19).

## Software
| Item | Paper (Code availability, p. 13) | Repository README |
|---|---|---|
| Python | 3.7 | 3.11.3 ([README.md:7](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/README.md#L7)) |
| numpy | 1.24.3 | 1.24.3 |
| pandas | 2.0.3 | 2.0.3 |
| scikit-learn | 1.2.2 | 1.2.2 |
| scipy | 1.10.1 | 1.10.1 |
| mat73 | — | 0.60 |
| matplotlib | — | 3.8.0 |
| seaborn | — | 0.13.0 |
| tqdm | — | 4.66.1 |
| neuroCombat | — | not listed; imported by all four analysis scripts (`run_leakage.py`, `leakage_sample_size.py`, `family_analysis/run_twin_analysis.py`, `family_analysis/run_family_leakage_simulation.py`) (`from neuroCombat import neuroCombat, neuroCombatFromTraining`) |

The Python versions disagree (D10). Note (ARA observation): numpy 1.24.3 and pandas 2.0.3 do not support Python 3.7, which makes the README's 3.11.3 the more plausible version; this is not stated by the authors.

- **Operating system**: README: «Linux verison 8.8» ([README.md:7](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/README.md#L7)).
- **Preprocessing software**: BioImage Suite (motion correction, regression of nuisance signals, filtering, Shen 268-node atlas); DSI-studio for DTI reconstruction (Methods p. 10, p. 12). Versions not specified in paper.

## Hardware
Not specified in paper. README: «the analysis in this paper is likely not practical to run on a personal computer, due to the many simulations and computational resources involved» ([README.md:18](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/README.md#L18)).

## Random seeds
- Full-dataset analyses: cross-validation seeds 0–99 (`--start_seed 0 --end_seed 99`; [run_leakage.py:50-51](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/run_leakage.py#L50-L51)); the same seed sets `KFold(..., random_state=seed)` and `random.seed(seed)` for subject leakage.
- Sample-size analysis: `--resample_seed` 0–9 for resampling and 10 k-fold seeds per resample ([leakage_sample_size.py:54-55](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L54-L55), [:153](https://github.com/mattrosenblatt7/leakage_neuroimaging/blob/0980c685342131b34958c3f00cdc3f6512de84ac/leakage_sample_size.py#L153)).
- Twin analysis and family simulation: `--seed` argument per run.

## Data access
Imaging and phenotype data are not redistributed: «the connectome files cannot be shared due to data sharing restrictions, and thus we do not provide data for running the main analysis code» (p. 13). Access routes stated in the paper's Data availability section (p. 13):
- ABCD — downloaded from the NIMH Data Archive (NDA).
- HBN — via the HBN portal through the Longitudinal Online Research and Imaging System (LORIS).
- HCPD — HCP-Development 2.0 Release, downloaded from the NDA (DOI 10.15154/1520708).
- PNC — dbGaP accession phs000607.v3.p2.

The scripts load per-dataset `*_feat.mat` files from the authors' cluster paths (not reproduced here); these files are not in the repository, so the analysis scripts cannot be run from the repository alone (the Peer Review File records a reviewer's failed attempt for this reason, pp. 23–24).

## What can be run from the repository
- `make_plots.ipynb` with `data/source_data.xlsx` and `data/pheno_similarity.csv` reproduces the figures from summary data.
- `evidence/results/source_data_check.py` (ARA-authored) recomputes medians and Δ ranges from the Source Data workbook; it needs pandas and openpyxl.
