# Preprocessing

## Data as received
- The paper uses the processed data as distributed by scFoundation (Norman) and GEARS (Replogle K562/RPE1, Adamson); it «did not attempt to improve the original quality control» (Main text, p. 1660). Expression values are logarithm-transformed («logarithm-transformed RNA sequencing expression values for 19,264 genes», Main text, p. 1657).

## Steps in the benchmark code
1. **Download and load** (`benchmark/src/prepare_perturbation_data.py`): Norman from the scFoundation figshare archive (line 52), loaded into a GEARS `PertData` object; other datasets via GEARS' loader.
2. **Splits**: Norman: singles + random half of doubles = train; remaining doubles split into 'test' and 'val' (lines 100–115). Single-perturbation datasets: GEARS 'simulation' split with the run's seed (lines 116–120).
3. **Pseudobulk**: R scripts average cells per condition with `glmGamPoi::pseudobulk` (e.g. `benchmark/src/run_linear_pretrained_model.R:87`) and compute the change from the mean control expression (lines 84, 88).
4. **Model-specific input conversions**:
   - UCE: log-normalised values are converted back to counts (`np.expm1(adata.X) / 1e4`, scaled so the smallest non-zero value per cell is 1; `benchmark/src/run_uce.py:68-73`); 100 control cells are sampled; perturbed genes are overwritten with ground-truth values (lines 76–91; see constraints D9).
   - scBERT: cells with fewer than 200 genes filtered, total-count normalised to 1e4 and log2-transformed (`benchmark/src/run_scbert.py:94-96`, code comment: "using the log2 differs from the original adata.X values"); fine-tuning data subsampled to 5,000 cells (line 102).
   - scGPT: conditions whose genes are not in its gene list are dropped (`benchmark/src/run_scgpt.py:140-151`).
   - scFoundation: conditions "IER5L+ctrl" and "LYL1+IER5L" removed from all splits (`benchmark/src/run_scfoundation.py:51-53`).
5. **Evaluation gene set**: the 1,000 genes with highest expression in the control condition (`expr_rank <= 1000`, `notebooks/double_perturbation_analysis.Rmd:139`; `notebooks/single_perturbation_analysis.Rmd:186`).
6. **Common perturbation set (single benchmark)**: perturbations with predictions from all main methods (`valid_perts`, `notebooks/single_perturbation_analysis.Rmd:94`), and, for Fig. 2c, from all methods including the transfer models (`valid_perts_including_transfer`, line 114).

## Exclusions
The Reporting Summary states "We did not exclude any data." The code removes a few conditions for scFoundation and scGPT (step 4); see constraints D10.
