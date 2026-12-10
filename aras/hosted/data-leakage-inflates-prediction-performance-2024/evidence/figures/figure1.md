# Figure 1: Summary of the prediction pipelines used in this study

- **Source**: Figure 1, Results (paper.pdf p. 2), Rosenblatt et al., Nature Communications 2024
- **Caption**: "Summary of the prediction pipelines used in this study. The various forms of leakage that may occur are shown in orange. Feature leakage, leaky site correction, leaky covariate regression, and subject leakage may occur prior to splitting the data into training and test sets. Family leakage may occur during the splitting of data."
- **Screenshot**: figure1.png
- **Figure type**: diagram
- **Extraction method**: visual_description
- **Reading confidence**: high

## Visual description
- **Components** (left to right):
  1. A 3-D block of cubes representing the dataset (purple cubes, with a green slab on one face).
  2. "K-fold split (accounts for families)" producing a Train (purple) / Test (green) column.
  3. "Covariate regression" with the within-fold equations printed in the figure:
     β_v = (C_trainᵀ C_train)⁻¹ C_trainᵀ X_v,train; X_v,train = X_v,train − C_train β_v; X_v,test = X_v,test − C_test β_v.
  4. "ComBat site correction" with the printed equations
     x_ij,v,train = (x_ij,v,train − α_v,train − γ_i,v,train)/δ_i,v,train + α_v,train and
     x_ij,v,test = (x_ij,v,test − α_v,train − γ_i,v,train)/δ_i,v,train + α_v,train, citing "(Fortin et al., 2018, 2017; Johnson et al., 2007)".
  5. "Model training and evaluation": "Feature selection", "Hyperparameter search", "Training and evaluation".
- **Connections**: arrows run dataset → K-fold split → covariate regression → ComBat site correction → model training and evaluation.
- **Annotations** (orange text = places where leakage can enter):
  - above the dataset block: "Feature leakage", "Duplicate subjects";
  - below the dataset block: "Site correction", "Covariate regression" (i.e. performed on the whole dataset before splitting);
  - below the K-fold split: "Family leakage".
- **What it conveys**: in the gold-standard pipeline every data-dependent step (covariate regression, ComBat, feature selection, hyperparameter search) is fitted on the training fold only and applied to the test fold; each studied leakage form moves one step before (or into) the split. Mirrored in `logic/solution/pipeline.md`.

## Claims supported
C01, C02, C03, C04, C05 (defines the pipelines compared).
