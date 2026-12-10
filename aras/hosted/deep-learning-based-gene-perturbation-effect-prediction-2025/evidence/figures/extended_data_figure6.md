# Extended Data Figure 6: Comparison of predicted and observed expression for HBG2 and HBZ
- **Source**: Extended Data Fig. 6 (PDF p. 13); Source Data file `41592_2025_2772_MOESM9_ESM.xlsx` (Sheet1); publisher image `41592_2025_2772_Fig8_ESM.jpg`
- **Caption**: "Comparison of predicted and observed expression for *HBG2* and *HBZ.* Comparison of the predicted expression (black squares), the observed expression values (points colored by interaction type), and the range of values that are considered additive (grey boxes) for all test perturbations with seed = 1. The grey horizontal line shows the expression of *HBG2* and *HBZ* without perturbation."
- **Screenshot**: extended_data_figure6.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: values "computed by ARA from Source Data" `MOESM9`; no values were read off pixels.
- **Plot kind**: dot plot (per-perturbation points; 8 model facets × 2 genes)
- **Axes**: X = double perturbation (categorical, sorted by observed expression); Y = expression of HBG2 (top block) or HBZ (bottom block), log-normalised, linear (HBG2 ticks 0–4; HBZ ticks 0, 2, 4).

## Summary per gene and model (Source Data: 39 test perturbations per gene and model, split 1, all with `pert_same_dir == TRUE`)

"LFC" = predicted (or observed) expression minus the control expression (`baseline`). Control expression: HBG2 1.686544, HBZ 1.590919.

| Model | HBG2 mean predicted LFC | HBG2 SD of predictions | HBZ mean predicted LFC | HBZ SD of predictions |
|---|---|---|---|---|
| No change | 0 | 0 | 0 | 0 |
| scGPT | 0.242 | 0.006 | 0.372 | 0.006 |
| scFoundation | 0.838 | 0.584 | 1.270 | 0.881 |
| UCE* | 0.266 | 0.002 | 0.450 | 0.003 |
| scBERT* | 0.266 | 0.000 | 0.449 | 0.000 |
| Geneformer* | 0.771 | 0.920 | 1.104 | 1.248 |
| GEARS | 0.939 | 0.165 | 1.481 | 0.186 |
| CPA | 0.811 | 0.214 | 1.221 | 0.173 |
| Observed (ground truth) | 0.980 | — | 1.409 | — |
| Additive expectation | 0.918 | — | 1.559 | — |

Observed interaction labels for the 39 perturbations: HBG2 15 Additive, 15 Buffering, 9 Synergy; HBZ 15 Additive, 20 Buffering, 4 Synergy.

## Trend summary
- No change, scGPT, UCE* and scBERT* predict a flat line close to the control level for every perturbation, although the observed expression of both genes rises by about one log unit on average.
- GEARS and CPA also predict a nearly constant value across perturbations (small SD), but it is well above the control level (mean predicted LFC 0.8–1.5).
- Only Geneformer* and scFoundation predictions vary substantially across perturbations.

## Discrepancy with the main text
The main text (printed p. 1659) states that all models except Geneformer and scFoundation predicted an LFC of about zero, like the 'no change' baseline, for these two genes (verbatim quote in `logic/claims.md`, C03 Sources). In the Source Data this holds for scGPT, UCE* and scBERT* (mean predicted LFC 0.24–0.45), but GEARS (0.939 / 1.481) and CPA (0.811 / 1.221) predict near-constant LFCs close to the observed averages (0.980 / 1.409). What GEARS and CPA share with the no-change baseline is that their predictions barely vary across perturbations, not that they are close to 0.
