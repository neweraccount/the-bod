# Extended Data Figure 10: Computational resource requirements
- **Source**: Extended Data Fig. 10 (PDF p. 18); Source Data file `41592_2025_2772_MOESM12_ESM.xlsx` (Sheet1); publisher image `41592_2025_2772_Fig12_ESM.jpg`
- **Caption**: "Computational resource requirements. The resource usage was measured for the Norman dataset, which had 19 624 genes and 81 143 cells grouped into 225 conditions. Each point is one of the five test-training splits. (**a**) Elapsed time on a log scale to fine-tune and predict the double perturbations. (**b**) Peak memory usage for each model was measured using GNU time. The points are colored by the respective GPU model that was used."
- **Screenshot**: extended_data_figure10.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: values "computed by ARA from Source Data" `MOESM12` (rows whose `name` starts with `norman_from_scfoundation`; `elapsed` in seconds converted to hours; `max_mem_kbytes` × 1000 bytes converted to GB, which reproduces the plotted 30–73 GB range). No values were read off pixels.
- **Plot kind**: strip/dot plot (one point per split)
- **Axes**: a: X = model (categorical), Y = duration, **log** scale (ticks 1 min, 10 min, 1 hour, 6 hours, 1 day, 3 days). b: X = model (categorical), Y = peak memory usage (RAM), linear, ticks 30–70 GB.

## Per-model resource use across the five splits

| Model | elapsed min (h) | elapsed median (h) | elapsed max (h) | peak memory min (GB) | peak memory max (GB) | GPU(s) recorded |
|---|---|---|---|---|---|---|
| Additive | 0.035 | 0.040 | 0.745 | 30.00 | 30.26 | none |
| scGPT | 3.075 | 3.378 | 4.717 | 33.32 | 33.58 | RTX 3090; A40 (one split) |
| scFoundation | 68.658 | 69.896 | 70.110 | 64.80 | 65.52 | A40 |
| UCE* (4-layer, plotted) | 1.248 | 1.319 | 1.349 | 41.67 | 41.91 | A40; L40s (one split) |
| UCE* 33-layer (not plotted) | 1.877 | 2.146 | 2.156 | 41.67 | 41.91 | A40; L40s |
| scBERT* | 3.654 | 3.831 | 4.229 | 72.78 | 73.04 | RTX 3090 |
| Geneformer* | 2.037 | 2.043 | 2.058 | 40.07 | 40.07 | H100 |
| GEARS | 2.269 | 2.310 | 2.348 | 64.35 | 66.75 | RTX 3090 |
| CPA | 0.217 | 0.302 | 0.305 | 56.66 | 57.00 | RTX 3090 |
| Ground truth (not plotted) | 0.034 | 0.052 | 0.052 | 30.63 | 30.88 | none |

## Trend summary
- scFoundation fine-tuning took 68.7–70.1 h per split (just under 3 days), consistent with the 3-day limit stated in Methods; all other models finished in under 5 h.
- The Additive baseline needed no GPU and minutes of wall time (one split took 0.745 h); peak memory of all methods is 30–73 GB; the ground-truth job, which only averages the observed data, already uses 30.63–30.88 GB.

## Discrepancies
- The caption gives "19 624 genes and 81 143 cells". The main text says "19,264 genes", Extended Data Fig. 1a gives "19 264 × 84 143", and the data file loaded by the code is `gse133344_k562gi_oe_pert227_84986_19264_withtotalcount.h5ad` (`benchmark/src/prepare_perturbation_data.py:59`). The caption's counts do not match these values.
- The benchmark README states for scFoundation "We used an L40S." (`benchmark/README.md:11`); the Source Data records an A40 for all five scFoundation runs.
