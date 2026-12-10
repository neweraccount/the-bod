# Extended Data Figure 1: Dataset Overview
- **Source**: Extended Data Fig. 1 (PDF p. 8); Source Data file `41592_2025_2772_MOESM5_ESM.xlsx` (sheets Panel B, Panel C); publisher image `41592_2025_2772_Fig3_ESM.jpg`
- **Caption**: "Dataset Overview. (**a**) Table with the size of the data and the number of perturbations. (**b**) UMAP on the perturbations per dataset (aggregated to the mean per perturbation). The position of the control condition without perturbation is shown in red, and a random selection of perturbations is labeled. (**c**) Change in the expression of the target gene of each perturbation. The base of the arrow indicates the expression without perturbation, and the tip indicates the expression after perturbation. For genes targeted multiple times in the Norman dataset, we show the average expression after perturbation."
- **Screenshot**: extended_data_figure1.png
- **Figure type**: mixed (a table; b scatter embedding; c arrow plot)
- **Extraction method**: exact_from_labels
- **Reading confidence**: high
- **Plot kind**: a table; b scatter (UMAP); c arrow/segment plot
- **Axes**: b: X, Y = UMAP coordinates, no tick values (unitless). c: X = gene expression (log-normalised), linear, 0–5; Y = perturbation target gene (categorical, sorted).

## Panel a: table (transcribed exactly)

| Dataset (cell line) | Size (Genes × Cells) | Perturbations |
|---|---|---|
| Norman (K562) | 19 264 × 84 143 | 124 double and 100 single perturbations |
| Replogle (K562) | 5 000 × 162 264 | 1 087 single perturbations |
| Replogle (RPE1) | 5 000 × 161 423 | 1 534 single perturbations |
| Adamson (K562) | 5 060 × 65 899 | 81 single perturbations |

## Panel b: UMAP (Source Data row counts; labels transcribed)

| Dataset | points in Source Data (perturbations + control) | labelled perturbations |
|---|---|---|
| Norman | 225 | MAP2K6, PLK4+STIL, FOXA3+FOXF1, RREB1, FOXA1, SGK1+S1PR2, CBL+UBASH3A |
| Replogle K562 | 1088 | RRP9, POLR2G, DHX33, CPSF3, LSM6, ATP6V0B, IPO9, POLR1B |
| Replogle RPE1 | 1535 | ISCU, SUGP1, FOXS1, ACSS2, EIF4A3, PELP1, CENPW |
| Adamson | 82 | CAD, IDH3A, FECH, DDOST, SCYL1, COPB1, MARS |

Each point count equals the number of perturbations in panel a plus one control condition. Colours: red = no perturbation, green = single perturbation, blue = double perturbation.

## Panel c: direction of target-gene change

Computed by ARA from Source Data `MOESM5` sheet "Panel C" (`prediction` = expression after perturbation, `baseline` = control expression):

| Dataset | target genes | genes whose expression decreased |
|---|---|---|
| Norman (CRISPR activation) | 100 | 2 |
| Replogle K562 (CRISPR interference) | 412 | 412 |
| Replogle RPE1 (CRISPR interference) | 650 | 650 |
| Adamson (CRISPR interference) | 81 | 81 |

Panel c shows fewer target genes for the Replogle data (412 and 650) than the number of perturbations in panel a (1 087 and 1 534); neither the paper nor the Source Data states why ("Not specified in paper").

## Trend summary
- Norman (overexpression) arrows point right (up-regulation) for 98 of 100 target genes; all CRISPRi target genes in the three knock-down datasets point left (down-regulation).
- The red control point ("No Perturbation") lies at the left edge of the Norman cloud (next to MAP2K6), near the centre of the Replogle K562 cloud, at the right edge of the Replogle RPE1 cloud (next to ACSS2) and inside the main Adamson cluster (next to IDH3A and FECH); each dataset has a few outlying perturbation clusters.
