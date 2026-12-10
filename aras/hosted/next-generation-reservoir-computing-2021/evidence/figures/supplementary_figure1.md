# Supplementary Figure 1: z return map of Lorenz63 and of the NG-RC forecast
- **Source**: Supplementary Figure 1, Supplementary Note 1 ("Return map"), SI p. 3
- **Caption**: "a) The z return map of Lorenz63 (blue +) overlaid with the z return map of the NG-RC forecast (red x). The NG-RC reproduces the long-term dynamics of the z variable accurately enough at this scale that it is difficult to see the true return map underneath. b) Detail of the region marked in a)."
- **Screenshot**: supplementary_figure1.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium (marker clouds; positions read against gridlines)
- **Plot kind**: scatter (return map, successive maxima)
- **Axes**: (a) X = M_i (linear, ≈30–47), Y = M_{i+1} (linear, ≈30–47); (b) zoom, X ≈34.6–35.5, Y ≈35.7–36.6, both linear

## Values (≈ read from the plot)
| Panel | Feature | Reading |
|---|---|---|
| a | Shape | Single-valued tent-like map; cusp at M_i ≈38.6, where the dense branches meet near M_{i+1} ≈45 and sparse markers reach the maximum ≈(38.6, 46.5) |
| a | Overlap | Red NG-RC markers cover the blue Lorenz63 markers almost everywhere at this scale |
| b | Overlap in the zoom | Red and blue points lie on nearly the same curve with small visible offsets between them |

No numerical error measure is given for the return map; the comparison is qualitative.

## Procedure (from Supplementary Note 1)
Maxima are found in a window of «1,000 time units» for both the NG-RC free run and Lorenz63, after interpolating z with «a degree-4 spline». Script: `LorenzConstLinQuadraticNVARtimedelayReturnMap-RK23.py` (see src/artifacts.md).

## Trend summary
The NG-RC return map matches the true one at full scale. In the paper's words, «Upon close inspection, we see that the NG-RC return map does not line up precisely with the true Lorenz63 return map», and the difference is «already small even when the NG-RC is trained for only 10 time units (400 total data points)». Supplementary Note 4 adds that the return map is «more sensitive to the training data set size» than NRMSE.
- **Supports**: C02
