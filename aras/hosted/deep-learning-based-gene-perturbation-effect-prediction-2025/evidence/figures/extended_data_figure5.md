# Extended Data Figure 5: Reoccurrence of genes and perturbations for top predictions
- **Source**: Extended Data Fig. 5 (PDF p. 12); Source Data file `41592_2025_2772_MOESM8_ESM.xlsx` (sheets Panel A, Panel B); publisher image `41592_2025_2772_Fig7_ESM.jpg`
- **Caption**: "Reoccurrence of genes and perturbations for top predictions. (**a**) Reoccurrence of genes and (**b**) perturbations among the 100 predictions that differed most from the additive expectation. The data is facetted by the test-training split. The ground truth column shows the genes and perturbations sorted by observed difference from the additive expectation. The highlighted genes and perturbations are the four most reoccurring ones."
- **Screenshot**: extended_data_figure5.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Data provenance**: the counts below are the Source Data values (`MOESM8`, column `n`), pivoted by ARA; nothing was read off pixels.
- **Plot kind**: stacked bar (5 facets, one per test–training split "seed: 1" … "seed: 5")
- **Axes**: X = model (categorical: Ground Truth, No Change, scGPT, scFoundation, UCE*, scBERT*, Geneformer*, GEARS, CPA); Y = No. occurrences among the top 100, linear, 0–100.

Highlighted genes (panel a): HBZ, HBG2, GYPB, SH3BGRL3. Highlighted perturbations (panel b): CEBPB+CEBPA, AHR+FEV, CEBPE+CEBPA, CEBPE+CEBPB. The Source Data also contains an `additive_model` row per split (all 100 in one category, an artefact of the Additive model having zero deviation everywhere); it is not plotted and not shown below.

## Source Data counts (each row sums to 100)


### Panel a: genes

| Seed | Method | HBZ | HBG2 | GYPB | SH3BGRL3 | Other |
|---|---|---|---|---|---|---|
| 1 | Ground truth | 14 | 8 | 3 | 5 | 70 |
| 1 | No change | 28 | 24 | 4 | 6 | 38 |
| 1 | scGPT | 31 | 21 | 4 | 6 | 38 |
| 1 | scFoundation | 15 | 12 | 7 | 9 | 57 |
| 1 | UCE* | 31 | 21 | 6 | 5 | 37 |
| 1 | scBERT* | 31 | 21 | 6 | 5 | 37 |
| 1 | Geneformer* | 18 | 10 | 4 | 2 | 66 |
| 1 | GEARS | 22 | 13 | 8 | 5 | 52 |
| 1 | CPA | 13 | 9 | 2 | 0 | 76 |
| 2 | Ground truth | 12 | 11 | 3 | 2 | 72 |
| 2 | No change | 21 | 21 | 4 | 7 | 47 |
| 2 | scGPT | 26 | 19 | 7 | 7 | 41 |
| 2 | scFoundation | 21 | 14 | 8 | 2 | 55 |
| 2 | UCE* | 25 | 18 | 8 | 3 | 46 |
| 2 | scBERT* | 25 | 18 | 8 | 3 | 46 |
| 2 | Geneformer* | 14 | 6 | 8 | 3 | 69 |
| 2 | GEARS | 19 | 16 | 8 | 9 | 48 |
| 2 | CPA | 15 | 11 | 2 | 0 | 72 |
| 3 | Ground truth | 12 | 8 | 3 | 4 | 73 |
| 3 | No change | 22 | 16 | 5 | 9 | 48 |
| 3 | scGPT | 22 | 18 | 7 | 7 | 46 |
| 3 | scFoundation | 14 | 10 | 6 | 7 | 63 |
| 3 | UCE* | 22 | 17 | 7 | 7 | 47 |
| 3 | scBERT* | 22 | 17 | 7 | 7 | 47 |
| 3 | Geneformer* | 15 | 12 | 10 | 2 | 61 |
| 3 | GEARS | 15 | 16 | 12 | 10 | 47 |
| 3 | CPA | 11 | 9 | 2 | 0 | 78 |
| 4 | Ground truth | 11 | 6 | 4 | 7 | 72 |
| 4 | No change | 21 | 24 | 10 | 9 | 36 |
| 4 | scGPT | 24 | 18 | 11 | 7 | 40 |
| 4 | scFoundation | 25 | 16 | 12 | 6 | 41 |
| 4 | UCE* | 25 | 18 | 11 | 7 | 39 |
| 4 | scBERT* | 25 | 18 | 11 | 7 | 39 |
| 4 | Geneformer* | 17 | 10 | 4 | 2 | 67 |
| 4 | GEARS | 18 | 8 | 9 | 8 | 57 |
| 4 | CPA | 10 | 4 | 2 | 0 | 84 |
| 5 | Ground truth | 10 | 6 | 4 | 3 | 77 |
| 5 | No change | 25 | 18 | 2 | 6 | 49 |
| 5 | scGPT | 27 | 18 | 5 | 6 | 44 |
| 5 | scFoundation | 24 | 16 | 7 | 6 | 47 |
| 5 | UCE* | 29 | 18 | 5 | 6 | 42 |
| 5 | scBERT* | 29 | 18 | 5 | 6 | 42 |
| 5 | Geneformer* | 18 | 14 | 7 | 1 | 60 |
| 5 | GEARS | 13 | 10 | 10 | 6 | 61 |
| 5 | CPA | 13 | 9 | 3 | 0 | 75 |

### Panel b: perturbations

| Seed | Method | CEBPB+CEBPA | AHR+FEV | CEBPE+CEBPA | CEBPE+CEBPB | Other |
|---|---|---|---|---|---|---|
| 1 | Ground truth | 45 | 6 | 0 | 4 | 45 |
| 1 | No change | 20 | 4 | 0 | 3 | 73 |
| 1 | scGPT | 21 | 3 | 0 | 4 | 72 |
| 1 | scFoundation | 13 | 4 | 0 | 4 | 79 |
| 1 | UCE* | 20 | 2 | 0 | 4 | 74 |
| 1 | scBERT* | 20 | 2 | 0 | 4 | 74 |
| 1 | Geneformer* | 6 | 2 | 0 | 6 | 86 |
| 1 | GEARS | 19 | 3 | 0 | 8 | 70 |
| 1 | CPA | 5 | 0 | 0 | 4 | 91 |
| 2 | Ground truth | 59 | 0 | 0 | 5 | 36 |
| 2 | No change | 30 | 0 | 0 | 9 | 61 |
| 2 | scGPT | 21 | 0 | 0 | 6 | 73 |
| 2 | scFoundation | 25 | 0 | 0 | 7 | 68 |
| 2 | UCE* | 28 | 0 | 0 | 5 | 67 |
| 2 | scBERT* | 28 | 0 | 0 | 5 | 67 |
| 2 | Geneformer* | 27 | 0 | 0 | 1 | 72 |
| 2 | GEARS | 8 | 0 | 0 | 5 | 87 |
| 2 | CPA | 6 | 0 | 0 | 6 | 88 |
| 3 | Ground truth | 0 | 7 | 44 | 4 | 45 |
| 3 | No change | 0 | 5 | 32 | 4 | 59 |
| 3 | scGPT | 0 | 2 | 27 | 5 | 66 |
| 3 | scFoundation | 0 | 5 | 19 | 3 | 73 |
| 3 | UCE* | 0 | 2 | 30 | 5 | 63 |
| 3 | scBERT* | 0 | 2 | 31 | 5 | 62 |
| 3 | Geneformer* | 0 | 0 | 9 | 5 | 86 |
| 3 | GEARS | 0 | 4 | 9 | 3 | 84 |
| 3 | CPA | 0 | 1 | 8 | 5 | 86 |
| 4 | Ground truth | 0 | 7 | 0 | 0 | 93 |
| 4 | No change | 0 | 6 | 0 | 0 | 94 |
| 4 | scGPT | 0 | 6 | 0 | 0 | 94 |
| 4 | scFoundation | 0 | 7 | 0 | 0 | 93 |
| 4 | UCE* | 0 | 6 | 0 | 0 | 94 |
| 4 | scBERT* | 0 | 6 | 0 | 0 | 94 |
| 4 | Geneformer* | 0 | 1 | 0 | 0 | 99 |
| 4 | GEARS | 0 | 8 | 0 | 0 | 92 |
| 4 | CPA | 0 | 0 | 0 | 0 | 100 |
| 5 | Ground truth | 26 | 4 | 29 | 0 | 41 |
| 5 | No change | 16 | 4 | 30 | 0 | 50 |
| 5 | scGPT | 17 | 2 | 28 | 0 | 53 |
| 5 | scFoundation | 18 | 2 | 21 | 0 | 59 |
| 5 | UCE* | 17 | 2 | 25 | 0 | 56 |
| 5 | scBERT* | 17 | 2 | 25 | 0 | 56 |
| 5 | Geneformer* | 4 | 0 | 6 | 0 | 90 |
| 5 | GEARS | 11 | 4 | 20 | 0 | 65 |
| 5 | CPA | 5 | 1 | 9 | 0 | 85 |

## Trend summary
- In every split, HBZ and HBG2 together make up a larger share of the top-100 predicted deviations for No Change, scGPT, UCE* and scBERT* than in the ground truth (for example split 1: 52 of 100 for No Change and 52 for scGPT vs 22 for the ground truth).
- UCE* and scBERT* have identical or nearly identical counts in every split.
- Among the models, CPA has the largest "Other" share in every split (72–84 of 100), and Geneformer* the second largest in splits 1, 2 and 4 (60–69 across splits); their top deviations are less concentrated on the four highlighted genes.
- In panel b, the perturbation mix of the models follows the ground truth's dominant perturbation in each split (e.g. CEBPB+CEBPA in splits 1–2, CEBPE+CEBPA in splits 3 and 5) mostly with smaller counts. Exceptions: in split 4 (ground-truth dominant AHR+FEV, 7 of 100), GEARS lists AHR+FEV 8 times and scFoundation 7 times, equal to the ground truth; in split 5, No Change lists CEBPE+CEBPA 30 times vs 29 in the ground truth.
