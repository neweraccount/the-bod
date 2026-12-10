# Related Work

Reference numbers are those of the paper's reference list. Citation contexts are paraphrased from the paper; verbatim quotes are marked «».

## RW01: Kapoor & Narayanan, 2023
- **DOI**: 10.1016/j.patter.2023.100804
- **Type**: extends
- **Delta**:
  - What changed: Kapoor & Narayanan surveyed leakage across 17 fields (329 papers) and gave a taxonomy of eight leakage types. This paper takes five of those types and measures their effect on connectome-based prediction in four neuroimaging datasets (Supplementary Table 1 maps each studied leakage form to their taxonomy).
  - Why: «Despite the prevalence and concern of leakage, the severity of performance inflation due to leakage in neuroimaging predictive models remains unknown.» (p. 1–2)
- **Claims affected**: C01, C02, C03, C04, C05
- **Adopted elements**: Leakage taxonomy and terminology («These leakage types span five of the leakage types described by Kapoor and Narayanan17»); definition of temporal leakage (excluded here).

## RW02: Kaufman et al., 2012
- **DOI**: 10.1145/2382577.2382579
- **Type**: imports
- **Delta**:
  - What changed: The general definition of leakage in data mining is applied to neuroimaging cross-validation.
  - Why: To fix a definition of leakage («information about the test data is introduced into the model during training16»).
- **Claims affected**: C01–C12 (definitional)
- **Adopted elements**: The definition of data leakage.

## RW03: Poldrack, Huckins & Varoquaux, 2020
- **DOI**: 10.1001/jamapsychiatry.2019.3671
- **Type**: extends
- **Delta**:
  - What changed: Their review flagged that 10 of 57 predictive-neuroimaging studies may have leaked through whole-dataset dimensionality reduction; this paper quantifies how much feature-selection leakage (a supervised dimensionality reduction) changes performance.
  - Why: Motivates feature leakage as a realistic failure mode.
- **Claims affected**: C01
- **Adopted elements**: Motivation only.

## RW04: Whelan & Garavan, 2014
- **DOI**: 10.1016/j.biopsych.2013.05.014
- **Type**: extends
- **Delta**:
  - What changed: They showed inflated performance from non-nested feature selection with random data; this paper repeats the demonstration with real connectomes and three real phenotypes in four datasets.
  - Why: «we think it is also useful to demonstrate this with neuroimaging data» (p. 11).
- **Claims affected**: C01, C06, C09
- **Adopted elements**: The leaky-feature-selection design (select features on the whole dataset, then cross-validate).

## RW05: Snoek, Miletić & Scholte, 2019
- **DOI**: 10.1016/j.neuroimage.2018.09.074
- **Type**: extends
- **Delta**:
  - What changed: Earlier work compared cross-validated and whole-dataset confound regression; this paper evaluates the same contrast in three phenotypes and four datasets, framed as leakage.
  - Why: «we build upon those previous works here by evaluating them in three phenotypes and four datasets through the view of leakage» (p. 12).
- **Claims affected**: C03
- **Adopted elements**: The OLS covariate-regression formulation (Eqs. 2–6) and the recommendation to regress covariates within folds.

## RW06: Chyzhyk, Varoquaux, Milham & Thirion, 2022
- **DOI**: Not given in paper (GigaScience 11, giac014)
- **Type**: extends
- **Delta**:
  - What changed: They showed that non-cross-validated confound regression on the whole dataset harms prediction performance; this paper reproduces the deflation in four neuroimaging datasets.
  - Why: Same as RW05.
- **Claims affected**: C03
- **Adopted elements**: Within-fold covariate regression as part of the gold standard.

## RW07: More, Eickhoff, Caspers & Patil, 2021
- **DOI**: Not specified in paper (book chapter: Machine Learning and Knowledge Discovery in Databases, Applied Data Science and Demo Track, Springer, pp. 3–18)
- **Type**: extends
- **Delta**:
  - What changed: Cited with RW05 and RW06 as earlier work showing covariate regression must be done within the cross-validation loop; this paper corroborates it.
  - Why: «Our results corroborate previous works, suggesting that covariate regression must be performed within the cross-validation loop to avoid false deflation of effect sizes38–40.» (p. 8)
- **Claims affected**: C03
- **Adopted elements**: Not specified in paper.

## RW08: Hamdan et al., 2022
- **DOI**: 10.48550/arXiv.2210.09232
- **Type**: bounds
- **Delta**:
  - What changed: Shows that confound removal can itself cause leakage; this paper notes it as a caveat to its own gold standard, which uses covariate regression.
  - Why: «performing covariate regression itself may lead to leakage41» (p. 8).
- **Claims affected**: C03, C11
- **Adopted elements**: None (cautionary).

## RW09: Spisak, 2022
- **DOI**: Not given in paper (GigaScience 11, giac082)
- **Type**: imports
- **Delta**:
  - What changed: Within-fold ComBat (fit on training data, apply to test data) is taken as the non-leaky way to correct site; the paper also cites it for applying ComBat separately from continuous-covariate regression.
  - Why: To define the gold-standard site correction.
- **Claims affected**: C04
- **Adopted elements**: Within-fold ComBat; separation of ComBat from covariate regression.

## RW10: Johnson, Li & Rabinovic, 2007; Fortin et al., 2017; Fortin et al., 2018
- **DOI**: 10.1093/biostatistics/kxj037; 10.1016/j.neuroimage.2017.08.047; 10.1016/j.neuroimage.2017.11.024
- **Type**: imports
- **Delta**:
  - What changed: The ComBat empirical-Bayes harmonisation model (Eq. 1) is used both correctly (within folds) and leakily (on the pooled data).
  - Why: The standard site-correction method in neuroimaging.
- **Claims affected**: C04
- **Adopted elements**: ComBat (Eq. 1), via the `neuroCombat` package in the code.

## RW11: Hosseini et al., 2020
- **DOI**: 10.1016/j.neubiorev.2020.09.036
- **Type**: bounds
- **Delta**:
  - What changed: Hyperparameter selection using test data was not studied here because «it has been previously studied in neuroimaging49»; the paper also cites ref. 49 for the lockbox approach.
  - Why: Scope.
- **Claims affected**: None directly (defines scope of excluded leakage forms).
- **Adopted elements**: Lockbox validation as a recommendation.

## RW12: Winkler et al., 2015
- **DOI**: 10.1016/j.neuroimage.2015.05.092
- **Type**: extends
- **Delta**:
  - What changed: Family structure is handled in permutation testing by multi-level block permutation; this paper studies family structure as a leakage source in cross-validated prediction.
  - Why: «family structure should be specifically accounted for in analysis pipelines, such as in permutation tests65» (p. 12).
- **Claims affected**: C05
- **Adopted elements**: The principle of respecting family blocks (here: family-aware folds).

## RW13: Shen et al., 2017 (connectome-based predictive modeling)
- **DOI**: 10.1038/nprot.2016.178
- **Type**: baseline
- **Delta**:
  - What changed: CPM is used as one of three regression models to test whether leakage effects depend on the model.
  - Why: A common model in functional connectivity prediction.
- **Claims affected**: C10
- **Adopted elements**: CPM (summary score of positive minus negative selected edges, then linear regression).

## RW14: Pedregosa et al., 2011 (scikit-learn)
- **DOI**: Not specified in paper (J. Mach. Learn. Res. 12:2825–2830)
- **Type**: imports
- **Delta**:
  - What changed: Ridge regression, SVR, random forests, grid search and folds come from scikit-learn.
  - Why: The paper recommends «well-maintained packages» to reduce leakage risk (Discussion).
- **Claims affected**: C01–C12 (implementation)
- **Adopted elements**: Ridge, SVR, random forests, GridSearchCV and KFold (family-aware folds are built by splitting family IDs with KFold; `run_leakage.py:200-209`).

## RW15: Scheinost et al., 2019
- **DOI**: 10.1016/j.neuroimage.2019.02.057
- **Type**: imports
- **Delta**:
  - What changed: Used for the definition of q² and for the recommendation of many cross-validation iterations.
  - Why: Standard practice guidance for predictive modelling in neuroimaging.
- **Claims affected**: C07, C12
- **Adopted elements**: q² (Eq. 7); r as a brain–behaviour metric; ≥100 cross-validation iterations.

## RW16: Varoquaux et al., 2017
- **DOI**: 10.1016/j.neuroimage.2016.10.038
- **Type**: imports
- **Delta**:
  - What changed: Cited with RW15 for performing many (≥100) iterations of k-fold cross-validation.
  - Why: Single splits are high-variance.
- **Claims affected**: C07
- **Adopted elements**: Repeated cross-validation (100 seeds).

## RW17: Marek et al., 2022
- **DOI**: 10.1038/s41586-022-04692-3
- **Type**: extends
- **Delta**:
  - What changed: They showed brain-wide association results are unreliable at small N; this paper shows that leakage effects are more variable at small N in prediction.
  - Why: «This result is consistent with recent findings regarding association studies21.» (p. 7)
- **Claims affected**: C07
- **Adopted elements**: Motivation for the sample-size analysis.

## RW18: Verstynen & Kording, 2023
- **DOI**: 10.1038/s41562-023-01560-6
- **Type**: extends
- **Delta**:
  - What changed: They showed that a retracted suicidal-ideation prediction result was due to feature-selection leakage; this paper quantifies the same leakage form systematically.
  - Why: Real-world evidence that feature leakage can overturn findings.
- **Claims affected**: C01
- **Adopted elements**: Motivating example.

## RW19: Rajpurkar et al., 2017 (CheXNet)
- **DOI**: 10.48550/arXiv.1711.05225
- **Type**: extends
- **Delta**:
  - What changed: A preprint that did not account for patients with multiple scans (subject leakage), corrected in a later version; this paper simulates subject leakage by duplicating participants.
  - Why: Real-world example of subject leakage.
- **Claims affected**: C02
- **Adopted elements**: Motivating example.

## RW20: Dockès, Varoquaux & Poline, 2021
- **DOI**: Not given in paper (GigaScience 10, giab055)
- **Type**: bounds
- **Delta**:
  - What changed: Cited for alternatives to covariate regression and site correction (covariate-only baseline models, leave-one-site-out prediction) that may suit some prediction settings better.
  - Why: Limitation of the gold-standard choice.
- **Claims affected**: C03, C04, C11
- **Adopted elements**: None (cited as an alternative).

## RW21: Shen, Tokoglu, Papademetris & Constable, 2013 (Shen 268-node atlas)
- **DOI**: 10.1016/j.neuroimage.2013.05.081
- **Type**: imports
- **Delta**:
  - What changed: The 268-node atlas defines the connectome edges.
  - Why: Standard parcellation in the authors' pipeline.
- **Claims affected**: C01–C12 (feature space)
- **Adopted elements**: 268-node functional atlas.

## RW22: Noble, Mejia, Zalesky & Scheinost, 2022
- **DOI**: 10.1073/pnas.2203020119
- **Type**: imports
- **Delta**:
  - What changed: Supplies the 10 canonical networks used for the subnetwork feature-selection comparison.
  - Why: To assess interpretation at the network level.
- **Claims affected**: C08
- **Adopted elements**: 10-network grouping (55 subnetworks).

## RW23: Carlini et al., 2019; Feldman, 2020
- **DOI**: Not specified in paper (USENIX Security Symposium 2019; STOC 2020)
- **Type**: bounds
- **Delta**:
  - What changed: Cited for memorisation in complex models; the paper expects neural networks to be «likely more susceptible to leakage» and did not test them.
  - Why: Limitation of model scope.
- **Claims affected**: C10
- **Adopted elements**: None directly. The twin analysis added a random forest «in case the other models (ridge regression, SVR, CPM) had too low of a memorization capacity» (SI p. 3); the SI does not cite refs 52–53 there.

## RW24: Botvinik-Nezer et al., 2020; Dafflon et al., 2022
- **DOI**: 10.1038/s41586-020-2314-9; 10.1038/s41467-022-31347-8
- **Type**: extends
- **Delta**:
  - What changed: Analytic-flexibility and multiverse studies; this paper adds that legitimate choices such as omitting covariate regression change results and coefficients.
  - Why: «researchers should consider how various analysis choices may affect results47,48» (p. 9).
- **Claims affected**: C11
- **Adopted elements**: Not specified in paper.

## Other cited works (background, datasets, infrastructure)

| Ref | Work | DOI | Role in paper |
|---|---|---|---|
| 1 | Tejavibulya et al., 2022, Mol. Psychiatry | 10.1038/s41380-022-01635-2 | Popularity of neuroimaging prediction; bias reduction with larger samples |
| 3 | Sui et al., 2020, Biol. Psychiatry | 10.1016/j.biopsych.2020.02.016 | Examples of cognition prediction |
| 4 | Barron et al., 2020, Cereb. Cortex | 10.1093/cercor/bhaa371 | Examples of cognition prediction |
| 5 | Song & Rosenberg, 2021, Curr. Opin. Behav. Sci. | 10.1016/j.cobeha.2020.12.007 | Examples of cognition prediction |
| 6 | Boyle et al., 2023, Eur. J. Neurosci. | 10.1111/ejn.15896 | Examples of cognition prediction |
| 7 | Tetereva & Pat, 2023, bioRxiv | 10.1101/2022.12.31.522374 | Examples of age prediction |
| 8 | Lund et al., 2022, Neuroimage Clin. | 10.1016/j.nicl.2021.102921 | Examples of age prediction |
| 9 | Kardan et al., 2022, Dev. Cogn. Neurosci. | 10.1016/j.dcn.2022.101123 | Examples of age prediction |
| 10 | Zhai & Li, 2019, Front. Hum. Neurosci. | 10.3389/fnhum.2019.00062 | Examples of age prediction |
| 11 | Gao et al., 2023, Nat. Ment. Health | 10.1038/s44220-022-00007-7 | Examples of clinical prediction |
| 12 | Wu et al., 2022, Cereb. Cortex | 10.1093/cercor/bhac145 | Examples of clinical prediction |
| 13 | Garrison et al., 2023, Am. J. Psychiatry | 10.1176/appi.ajp.21121207 | Examples of clinical prediction |
| 14 | Spisak, Bingel & Wager, 2023, Nature | 10.1038/s41586-023-05745-x | Prediction evaluated on unseen participants |
| 15 | Bzdok, Varoquaux & Steyerberg, 2021, JAMA Psychiatry | 10.1001/jamapsychiatry.2020.2549 | Prediction vs association |
| 19 | Poldrack et al., 2017, Nat. Rev. Neurosci. | 10.1038/nrn.2016.167 | Reproducibility crisis |
| 20 | Botvinik-Nezer & Wager, 2022, Biol. Psychiatry CNNI | 10.1016/j.bpsc.2022.12.006 | Reproducibility crisis |
| 22 | Casey et al., 2018 (ABCD) | 10.1016/j.dcn.2018.03.001 | Dataset |
| 23 | Alexander et al., 2017 (HBN) | 10.1038/sdata.2017.181 | Dataset |
| 24 | Somerville et al., 2018 (HCPD) | 10.1016/j.neuroimage.2018.08.050 | Dataset |
| 25 | Satterthwaite et al., 2014 (PNC) | 10.1016/j.neuroimage.2013.07.064 | Dataset |
| 26 | Satterthwaite et al., 2016 (PNC) | 10.1016/j.neuroimage.2015.03.056 | Dataset |
| 32 | Koten et al., 2009, Science | 10.1126/science.1167371 | Heritability of brain function |
| 33 | Adhikari et al., 2018, Pac. Symp. Biocomput. | Not specified in paper | Heritability of resting-state fMRI |
| 34 | Zhao et al., 2019, Cereb. Cortex | 10.1093/cercor/bhy157 | Heritability of brain volumes |
| 42 | Horien et al., 2021, Nat. Hum. Behav. | 10.1038/s41562-020-01005-4 | Nested dependencies in large datasets |
| 43 | Li et al., 2022, Sci. Adv. | 10.1126/sciadv.abj1812 | Model bias / representativeness |
| 44 | Chen et al., 2023, JAMA Netw. Open | 10.1001/jamanetworkopen.2023.1671 | Model bias / representativeness |
| 45 | Wang, Chaudhari & Davatzikos, 2023, PNAS | 10.1073/pnas.2211613120 | Model bias / representativeness |
| 51 | Yeung et al., 2022, Neuroimage | 10.1016/j.neuroimage.2022.119275 | Most common model types in connectivity prediction |
| 54 | Papademetris et al., 2006 (BioImage Suite) | Not specified in paper | Preprocessing software |
| 56 | Achenbach & Ruffle, 2000 (CBCL) | 10.1542/pir.21.8.265 | Attention problems measure (ABCD, HBN, HCPD) |
| 57 | Wechsler, 2014 (WISC-V) | Not specified in paper | Matrix reasoning measure |
| 58 | Miller et al., 2003 (SIPS) | Not specified in paper | Attention measure in PNC |
| 59 | Bilker et al., 2012 | 10.1177/1073191112446655 | Penn Matrix Reasoning (PNC) |
| 60 | Moore et al., 2015 | 10.1037/neu0000093 | Penn CNB (PNC) |
| 62 | McKeown et al., 1998, Hum. Brain Mapp. | 10.1002/(SICI)1097-0193(1998)6:3<160::AID-HBM5>3.0.CO;2-1 | ICA as unsupervised dimensionality reduction (excluded leakage form) |
| 63 | Chen et al., 2008, Brain Res. | 10.1016/j.brainres.2008.08.028 | Group ICA (excluded leakage form) |
| 66 | Rosenblatt et al., 2024, Zenodo | 10.5281/zenodo.10570213 | Archived code |
| 67 | Harris et al., 2020 (NumPy) | 10.1038/s41586-020-2649-2 | Software |
| 68 | pandas development team, 2024 | 10.5281/zenodo.10537285 | Software |
| 69 | Virtanen et al., 2020 (SciPy) | 10.1038/s41592-019-0686-2 | Software |
