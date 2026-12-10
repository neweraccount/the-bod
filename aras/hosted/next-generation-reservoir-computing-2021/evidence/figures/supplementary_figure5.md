# Supplementary Figure 5: Testing NRMSE vs training data set size (Lorenz63 forecasting)
- **Source**: Supplementary Figure 5, Supplementary Note 4, SI p. 8
- **Caption**: "NG-RC performance with training data set size for the Lorenz63 forecasting task corresponding to Fig. 2."
- **Screenshot**: supplementary_figure5.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium (small figure; points and error bars read against a linear 0–0.03 axis)
- **Plot kind**: scatter with error bars
- **Axes**: X = training data set size (linear, 160–960 points); Y = testing NRMSE (linear, 0–0.03)

## Values (≈ read from the plot)
| Training points | Testing NRMSE (≈) |
|---|---|
| 160 | ≈0.019 (error bar ≈0.008–0.030) |
| 200 | ≈0.013 (error bar ≈±0.007) |
| 240 | ≈0.0045 |
| 280 | ≈0.0035 |
| 320 | ≈0.005 |
| 360 | ≈0.003 |
| 400 | ≈0.0025 |
| 440 | ≈0.004 |
| 480 | ≈0.0055 |
| 520 | ≈0.003 |
| 560 | ≈0.004 |
| 600 | ≈0.0025 |
| 640–680 | ≈0.003 |
| 720–800 | ≈0.0035–0.004 |
| 840 | ≈0.0025 |
| 880 | ≈0.0035 |
| 920–960 | ≈0.003 |

Per Supplementary Note 4, each point is «averaged over 20 different temporal segments, for α=2.5×10-6 for all cases». The note does not say what the error bars are; in the code they are the standard error of the mean over the 20 segments (`LorenzConstLinQuadraticNVAR-NRMSE-vsTraintime.py:190`, `np.std(test_nrmse_v)/np.sqrt(npts)`, `npts=20` at `:22`), and the 21 training lengths are spaced evenly (`npts_train=21`, `:23`), matching the 160–960 range in steps of 40 points.

## Trend summary
Error and its spread are large at 160–200 points and drop to a ≈0.003–0.006 plateau from ≈240 points on, with no further systematic decrease to 960. The paper: «Around 250 training data points, the error saturates, indicating that no more data is needed for good, generalized performance». It adds that the return map «is more sensitive to the training data set size», so NRMSE saturation is not the whole picture.
- **Supports**: C03, C04, C12
