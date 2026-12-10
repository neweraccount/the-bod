# Supplementary Table 1 - Summary of the leakage types used in this study and their mapping to Kapoor and Narayanan

**Source**: Supplementary Table 1, Supplementary Information section S1 (41467_2024_46150_MOESM1_ESM.pdf p. 1)
**Caption**: "Supplementary Table 1. Summary of the leakage types used in this study and their mapping to those used by Kapoor and Narayanan 17."
**Screenshot**: supp_table1.png
**Extraction type**: raw_table

| Leakage type | Why is it leakage? | Relation to Kapoor and Narayanan 17 |
| --- | --- | --- |
| Leaky feature selection | If the test data contributes to the feature selection process, there is no assessment of generalizability of the feature selection from training to test data. | Feature selection jointly on the training and test sets |
| Leaky site correction | If sites are controlled for in the training/test data simultaneously, then the test data indirectly leaks information back into the model training via the site correction parameters. | Pre-processing on the training and test sets |
| Leaky covariate regression | If covariates are regressed in the training/test data simultaneously, then the test data indirectly leaks information back into the model training via the covariate regression parameters. | Pre-processing on the training and test sets |
| Family leakage | Having one family member in the training dataset and another in the test dataset breaches the independence between training/test data. This could be particularly relevant for heritable behaviors. | Non-independence between the training and test sets; Sampling bias |
| Subject leakage | Similar to family leakage, if subjects are repeated across the training and test sample, then the model training is directly affected by a subject that can also be in the test dataset. | Duplicate data points |

All five rows of the source table are reproduced; cell text is transcribed verbatim from the PDF. Reference 17 is Kapoor & Narayanan 2023 (`../../logic/related_work.md`, RW01).

Claims supported: C01, C02, C03, C04, C05.
