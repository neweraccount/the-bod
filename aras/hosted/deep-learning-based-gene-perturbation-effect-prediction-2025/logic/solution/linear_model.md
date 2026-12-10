# Linear baseline model and embedding substitution

## Mathematical formulation (Main text, equation (1); Methods, equation (3))

Given the training pseudobulk matrix $Y_{train}$ (read-out genes × training perturbations), a gene embedding $G$ (genes × K) and a perturbation embedding $P$ (perturbations × L):

$$\operatorname{argmin}_W \lVert Y_{train} - (G W P^{T} + b)\rVert_2^2,\qquad b = \tfrac{1}{N}\textstyle\sum_i Y^{train}_{:i}$$

$$W = (G^TG + \lambda I)^{-1} G^T (Y_{train} - b) P (P^TP + \lambda I)^{-1},\qquad \lambda = 0.1$$

$$\hat{Y} = G W \tilde{P}^T + b$$

where $\tilde{P}$ holds the rows of G for the genes perturbed in the test data.

## Default embeddings (Methods)
1. Run PCA on $Y_{train}$ and take the top K = 10 principal components as G.
2. Subset G to the rows of the genes perturbed in the training data; use this as P.
3. Solve for W with the normal equations above.
4. Predict unseen perturbations with $\tilde{P}$ (rows of G for the test targets); a perturbation whose target gene is not a read-out gene cannot be predicted.

## Implementation notes from the code (`benchmark/src/run_linear_pretrained_model.R`)
- Defaults: `--pca_dim` 10 (line 8), `--ridge_penalty` 0.1 (line 9).
- `solve_y_axb` (lines 33–57) centres Y by its row means (`center <- rowMeans(Y)`, line 38) and solves the two-sided ridge system (line 45).
- The model is fitted on the change relative to control: `assay(psce, "change") <- assay(psce, "X") - baseline` (line 88), with `baseline` the mean control expression (line 84); the prediction adds both back: `gene_emb_sub %*% coefs$K %*% pert_emb_all + coefs$center + baseline` (line 160). Since the control mean is subtracted and re-added, this is algebraically the same as the paper's formulation with b = row means of $Y_{train}$.
- In the code, the default ("training_data") gene embedding is `pca$x` from `irlba::prcomp_irlba` on the training pseudobulks (lines 95–98) and the default perturbation embedding is `t(pca$x)` of the same PCA (lines 115–118), matched to perturbations by name (line 137).
- Random embeddings draw standard normal matrices with `pca_dim` columns/rows (lines 107–110, 127–130).

## Substituted embeddings (Methods; Fig. 2b, 2c)
| Variant | Embedding | Paper description | Code |
|---|---|---|---|
| LM with G from scGPT | G | "following their tutorial on gene regulatory inference" | `benchmark/src/extract_gene_embedding_scgpt.py:106` (`model.encoder` over all vocabulary gene IDs) |
| LM with G from scFoundation | G | "directly from the pretrained model weights (‘pos_emb.weight’)" | `benchmark/src/extract_gene_embedding_scfoundation.py:24` |
| LM with P from GEARS | P | "spectral embedding of the pathway membership matrix" | `benchmark/src/extract_pert_embedding_from_gears.R:30-31`: adjacency spectral embedding of the GO similarity graph with `no = 2` dimensions (see constraints D6) |
| LM with P from Replogle | P | "10-dimensional PCA on the columns of the matrix with the perturbation means of the reference data" | `benchmark/src/extract_pert_embedding_pca.R:43-44` (default `pca_dim` 10, line 7) |
| LM with random G / random P | G or P | random embedding | `run_linear_pretrained_model.R:107-110`, `127-130` |

The reference data for "P from Replogle" is RPE1 when predicting K562, and K562 when predicting RPE1 and Adamson (Main text; `notebooks/single_perturbation_analysis.Rmd:517-519`).

## Relation to the additive model (Methods)
The additive model is the special case $G = Y_{single}$ (no dimension reduction), P a binary coding with 1s for the perturbed genes, $W = I$ and $b = -y^{\varnothing}$.

## Complexity
Not specified in paper.
