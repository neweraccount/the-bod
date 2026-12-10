# Extended Data Figure 3: Distribution of the observed difference from the additive model
- **Source**: Extended Data Fig. 3 (PDF p. 10); Source Data file `41592_2025_2772_MOESM7_ESM.xlsx` (Sheet1); publisher image `41592_2025_2772_Fig5_ESM.jpg`
- **Caption**: "Distribution of the observed difference from the additive model. (**a**) Quantile-quantile plot comparing the distribution of the differences between observed expression values and the additive expectation against a standard normal distribution. The slope of the line is the standard deviation of the null model. (**b**) Histogram of the differences with a red curve overlayed that shows the null distribution fitted using *locfdr*. Values under the curve are grey, and the black bars show the observations that exceed what we would expect under the null model. The vertical bar shows the upper and lower thresholds for which the observations have a false discovery rate of less than 5% (that is, the grey fraction of the bars outside the vertical lines is 5%). The numbers at the top count the observations per group."
- **Screenshot**: extended_data_figure3.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: high (printed counts); medium (threshold positions, read from the axis)
- **Plot kind**: a quantile-quantile scatter with reference line; b histogram with fitted density
- **Axes**: a: X = quantiles of a standard normal distribution, linear, ≈ −4.5 to 4.5; Y = quantiles of the observed expression minus additive expectation, linear, ≈ −1.7 to 1.1. b: X = observed LFC over additive expectation, linear, ≈ −0.45 to 0.45; Y = density, linear, 0–6.

## Panel b: counts per group (printed data labels, exact)

| Group | Observations |
|---|---|
| below the lower threshold | 1,408 |
| between the thresholds (non-interaction) | 118,965 |
| above the upper threshold | 3,627 |

1,408 + 118,965 + 3,627 = 124,000 = 124 double perturbations × 1,000 read-out genes. 1,408 + 3,627 = 5,035, the number of genetic interactions stated in the main text.

## Panel b: thresholds (read from the plot)

| Threshold | position |
|---|---|
| lower | ≈ −0.21 |
| upper | ≈ 0.20 |

## Source Data checks (computed by ARA from Source Data `MOESM7`)

| Quantity | value |
|---|---|
| rows | 124,000 (column `seed` = 1 only; 124 `pert_group` values; `rank` ≤ 1000) |
| mean of `error` (observed AB − (A + B − ctrl)) | 0.0135 |
| standard deviation of `error` | 0.0944 |
| minimum / maximum of `error` | −1.6658 / 1.0873 |

The notebook fits the null with `locfdr::locfdr(filter_gt_df$error, nulltype = 1)` after `set.seed(1)` and picks each threshold as the observed deviation whose local fdr is closest to 0.05 (`notebooks/double_perturbation_analysis.Rmd:410-427`). The fitted null standard deviation (the slope of the line in panel a) is not printed in the paper.

## Trend summary
- The QQ plot follows the reference line between roughly the 10th and 90th percentiles and departs in both tails, more strongly in the lower tail: the differences are a narrow central null plus heavy tails.
- More observations exceed the upper threshold than the lower one (3,627 vs 1,408).
