# Supplementary Figure 2: Output weights W_out for the Lorenz63 forecasting task
- **Source**: Supplementary Figure 2, Supplementary Note 2 ("Forecasting task"), SI p. 4
- **Caption**: "Elements of the training output weight matrix for the forecasting task. The red (blue) bars indicate terms that are found (not found) directly in the vector field."
- **Screenshot**: supplementary_figure2.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium (bar ends read against gridlines at ±0.25/0.5 steps; small bars ±0.02)
- **Plot kind**: horizontal bar chart, three panels (one per output variable), 28 rows (c, 6 linear, 21 quadratic)
- **Axes**: X = [W_out]_x (linear, ≈−0.85 to 0.85), [W_out]_y (linear, ≈−0.7 to 1.4), [W_out]_z (linear, ≈−0.35 to 0.45); Y = feature label (categorical)

## Values (≈ read from the plot; only bars with |value| ≳ 0.04 listed)
Red = term appears in Eq. 7 (Lorenz63 vector field); blue = does not.

| Feature | [W_out]_x | [W_out]_y | [W_out]_z |
|---|---|---|---|
| c | ≈0 | ≈0 | ≈0 |
| x(t) | ≈+0.76 (red) | ≈+1.28 (red) | ≈0 |
| y(t) | ≈+0.32 (red) | ≈−0.12 (red) | ≈+0.05 |
| z(t) | ≈−0.21 | ≈−0.27 | ≈−0.04 (red) |
| x(t−dt) | ≈−0.84 | ≈−0.47 | ≈−0.04 |
| y(t−dt) | ≈−0.30 | ≈0 | ≈−0.06 |
| z(t−dt) | ≈+0.21 | ≈+0.21 | ≈−0.01 |
| x(t)x(t) | ≈+0.12 | ≈+0.41 | ≈−0.15 |
| x(t)y(t) | ≈−0.02 | ≈−0.11 | ≈−0.24 (red) |
| x(t)z(t) | ≈−0.02 | ≈+0.19 (red) | ≈+0.03 |
| x(t)x(t−dt) | ≈−0.18 | ≈−0.69 | ≈+0.18 |
| x(t)y(t−dt) | ≈−0.03 | ≈−0.14 | ≈+0.40 |
| x(t)z(t−dt) | ≈0 | ≈−0.32 | ≈−0.03 |
| y(t)x(t−dt) | ≈0 | ≈+0.05 | ≈+0.21 |
| z(t)x(t−dt) | ≈0 | ≈−0.21 | ≈−0.02 |
| x(t−dt)x(t−dt) | ≈+0.07 | ≈+0.26 | ≈−0.05 |
| x(t−dt)y(t−dt) | ≈+0.02 | ≈+0.09 | ≈−0.32 |
| x(t−dt)z(t−dt) | ≈0 | ≈+0.21 | ≈+0.02 |
| y(t−dt)y(t−dt) | ≈0 | ≈0 | ≈−0.04 |

All other rows are near zero at this scale (see Supplementary Figure 3 for the zoom).

## Trend summary
*ARA reading*: in every column the largest blue (not-in-vector-field) bars are of the same order as the red ones, and in the x and z columns they are larger: x column, x(t−dt) ≈−0.84 vs red x(t) ≈+0.76; y column, x(t)x(t−dt) ≈−0.69 vs red x(t) ≈+1.28; z column, x(t)y(t−dt) ≈+0.40 and x(t−dt)y(t−dt) ≈−0.32 vs red x(t)y(t) ≈−0.24. The paper's reading: «there are many substantial components that do not appear directly in the vector field that result from stepping the vector field forward in time, which defines the flow». The paper also says the components «vary smoothly with the regularization parameter α over the range we consider»; no α sweep of W_out is shown. Code note (D01): the plot script that produced this run sets the constant feature to 0 during forecasting; this does not affect the trained W_out shown here.
- **Supports**: C08
