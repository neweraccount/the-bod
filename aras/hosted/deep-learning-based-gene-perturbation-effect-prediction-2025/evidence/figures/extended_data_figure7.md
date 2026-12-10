# Extended Data Figure 7: Variation of the predicted and observed expression values
- **Source**: Extended Data Fig. 7 (PDF p. 14); no Source Data provided for this figure (the Data availability statement lists Source Data for "Extended Data Figs. 1–3, 5, 6 and 8–10"); publisher image `41592_2025_2772_Fig9_ESM.jpg`
- **Caption**: "Variation of the predicted and observed expression values. Histogram of the standard deviation per gene for the predicted and observed expression values across perturbations facetted by the model. The red vertical bar indicates the mean of the standard deviations for the ground truth for (**a**) the Norman dataset and (**b**) the Replogle K562 dataset. The data reflects the variation for the 1 000 most highly expressed genes and is aggregated across five test-training splits. *LM*: linear model."
- **Screenshot**: extended_data_figure7.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium (bar heights and positions read by eye; no data labels)
- **Plot kind**: histogram (a: 10 facets; b: 9 facets)
- **Axes**: X = "pseudo log of the expression Standard Deviation per Gene", pseudo-log scale (ticks 0.00, 0.02, 0.10, 0.50, 1.50; linear near 0, logarithmic above); Y = count, linear (a: 0–5000; b: 0–2000).

## Approximate readings

| Panel | Facet | Location of the bulk of the histogram (SD per gene) | Note |
|---|---|---|---|
| a (Norman) | Ground Truth | ≈ 0.05–0.3, peak ≈ 0.1 | red line (ground-truth mean SD) ≈ 0.12 |
| a | No Change | single bar at 0 (≈ 5000 genes) | no variation by construction |
| a | Additive | ≈ 0.05–0.3, peak ≈ 0.1 | similar to ground truth |
| a | scGPT | tall bar near 0 (≈ 2500), remainder ≈ 0.005–0.05 | below the red line |
| a | scFoundation | ≈ 0.003–0.1, spread out | mostly below the red line |
| a | UCE* | single bar at ≈ 0 (≈ 5000) | |
| a | scBERT* | single bar at ≈ 0 (≈ 5000) | |
| a | Geneformer* | ≈ 0.04–0.3, peak ≈ 0.1 | similar to ground truth |
| a | GEARS | ≈ 0.01–0.1, peak ≈ 0.03 | below the red line |
| a | CPA | ≈ 0.08–0.3, peak ≈ 0.12 | narrow peak near the red line |
| b (Replogle K562) | Ground Truth | ≈ 0.07–0.3, peak ≈ 0.12 | red line ≈ 0.13 |
| b | Mean | single bar at 0 (≈ 2000) | no variation by construction |
| b | LM based on training | ≈ 0.005–0.1, peak ≈ 0.02 | below the red line |
| b | scGPT | ≈ 0.01–0.1, peak ≈ 0.03 | below the red line |
| b | UCE* | single bar at ≈ 0 (≈ 2000) | |
| b | scBERT* | single bar at ≈ 0 (≈ 2000) | |
| b | Geneformer* | ≈ 0.005–0.04, peak ≈ 0.015 | below the red line |
| b | GEARS | ≈ 0.02–0.15, peak ≈ 0.04 | below the red line |
| b | LM with P from RPE1 Replogle | ≈ 0.01–0.15, peak ≈ 0.07 | closest to the ground truth among the predictions |

## Trend summary
- For most genes, UCE* and scBERT* predictions do not vary across perturbations, in both datasets; scGPT predictions barely vary on Norman.
- GEARS and scFoundation predictions vary much less than the ground truth on Norman; all deep learning models vary less than the ground truth on Replogle K562.
- The Additive model (Norman) and, to a lesser degree, the LM with P from RPE1 (Replogle K562) reproduce the spread of the ground truth best.

## Discrepancy
The caption says the data are "aggregated across five test-training splits". That is true for the Norman panel (a: ≈ 5000 = 1,000 genes × 5 splits in the single bars at 0), but the single perturbation benchmark ran only two splits (`seeds = 1:2`, `benchmark/submission/run_perturbation_benchmark.R:100`), and panel b's single bars reach ≈ 2000 = 1,000 genes × 2 splits.
