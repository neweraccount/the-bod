# Datasets

All four datasets are public, previously published Perturb-seq-type CRISPR screens; this study generated no new data. No human participants are involved (Reporting Summary: N/A for ethics and participants). Licensing of the underlying data is not stated in the paper.

| Dataset (cell line) | Technology | Size (genes × cells) | Perturbations | Source used | Benchmark |
|---|---|---|---|---|---|
| Norman et al. 2019 (K562) | CRISPR activation (overexpression) | 19 264 × 84 143 | 124 double and 100 single | reprocessed by scFoundation; https://figshare.com/ndownloader/files/44477939; file `gse133344_k562gi_oe_pert227_84986_19264_withtotalcount.h5ad` (`benchmark/src/prepare_perturbation_data.py:52,59`) | double |
| Replogle et al. 2022 (K562, essential) | CRISPR interference | 5 000 × 162 264 | 1 087 single | via GEARS; https://dataverse.harvard.edu/api/access/datafile/7458695 | single |
| Replogle et al. 2022 (RPE1, essential) | CRISPR interference | 5 000 × 161 423 | 1 534 single | via GEARS; https://dataverse.harvard.edu/api/access/datafile/7458694 | single; also reference P for K562 |
| Adamson et al. 2016 (K562) | CRISPR interference | 5 060 × 65 899 | 81 single | via GEARS; https://dataverse.harvard.edu/api/access/datafile/6154417 | single |

Sizes and perturbation counts are from Extended Data Fig. 1a (`evidence/figures/extended_data_figure1.md`); data links from "Data availability". The Norman file name contains the tokens `pert227`, `84986` and `19264`; the gene count matches Extended Data Fig. 1a (19 264), but `84986` and `pert227` differ from the 84 143 cells in Extended Data Fig. 1a and the 225 conditions in the Extended Data Fig. 10 caption. The paper does not explain the difference.

## Variables
- Per cell: log-normalised expression of each gene (`adata.X`, described in `run_uce.py:68` as `log(c / (s / 10k) + 1)`), the perturbation `condition` (e.g. "CEBPE+CEBPB", "FOXA1+ctrl", "ctrl").
- Per condition (derived): pseudobulk mean expression.

## Interaction structure of the Norman data (Extended Data Fig. 3; Fig. 1e)
Of 124,000 (double perturbation × top-1,000 gene) values, 5,035 are interactions at 5% FDR: 2,878 buffering, 761 synergy, 1,396 other, 0 opposite.

## Target-gene behaviour (Extended Data Fig. 1c)
98 of 100 Norman target genes increase after CRISPRa; all target genes shown for the CRISPRi datasets (412 K562, 650 RPE1, 81 Adamson) decrease.
