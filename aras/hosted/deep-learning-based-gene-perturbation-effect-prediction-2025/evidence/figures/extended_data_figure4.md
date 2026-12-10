# Extended Data Figure 4: Alternative measures how well each model detects genetic interactions
- **Source**: Extended Data Fig. 4 (PDF p. 11); no Source Data provided for this figure (the Data availability statement lists Source Data for "Extended Data Figs. 1–3, 5, 6 and 8–10"); publisher image `41592_2025_2772_Fig6_ESM.jpg`
- **Caption**: "Alternative measures how well each model detects genetic interactions. (**a**) Precision-recall and (**b**) receiver operator curve for all models distinguishing interactions from additive combinations. The numbers in parenthesis are the area under the curve (AUC) with the standard error across five test-training splits. *TP*: true positive, *FP*: false positive, *FN*: false negative, *TN*: true negative."
- **Screenshot**: extended_data_figure4.png
- **Figure type**: quantitative_plot
- **Extraction method**: exact_from_labels
- **Reading confidence**: high (legend values); curves are not digitised
- **Plot kind**: line (5 facets per panel, one per test–training split "seed: 1" … "seed: 5")
- **Axes**: a: X = recall TPR = TP/(TP+FN), linear, 0–1; Y = precision TP/(TP+FP), linear, 0–1. b: X = false positive rate FP/(FP+TN), linear, 0–1; Y = recall TP/(TP+FN), linear, 0–1; grey dashed diagonal = random classifier.

## AUC ± standard error across five splits (legend labels, exact)

| Model | PRC AUC | ROC AUC |
|---|---|---|
| No Change | 0.33 ± 0.03 | 0.84 ± 0.01 |
| scGPT | 0.29 ± 0.03 | 0.81 ± 0.01 |
| UCE* | 0.29 ± 0.03 | 0.81 ± 0.01 |
| scBERT* | 0.29 ± 0.03 | 0.81 ± 0.01 |
| scFoundation | 0.19 ± 0.02 | 0.72 ± 0.01 |
| GEARS | 0.18 ± 0.02 | 0.75 ± 0.03 |
| Geneformer* | 0.18 ± 0.02 | 0.76 ± 0.02 |
| CPA | 0.11 ± 0.02 | 0.66 ± 0.02 |

Legends are ordered by AUC within each panel (PRC: No Change, scGPT, UCE*, scBERT*, scFoundation, GEARS, Geneformer*, CPA; ROC: No Change, scGPT, scBERT*, UCE*, Geneformer*, GEARS, scFoundation, CPA).

## Trend summary
- No Change has the highest PRC AUC and ROC AUC; no deep learning model exceeds it.
- scGPT, UCE* and scBERT* are tied just below No Change; CPA is lowest in both panels.
- The order of scFoundation, GEARS and Geneformer* differs between PRC and ROC, but all three are below scGPT/UCE*/scBERT*.
