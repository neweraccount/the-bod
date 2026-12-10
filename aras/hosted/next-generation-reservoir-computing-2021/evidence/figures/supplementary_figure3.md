# Supplementary Figure 3: Zoom of W_out for the Lorenz63 forecasting task
- **Source**: Supplementary Figure 3, Supplementary Note 2 ("Forecasting task"), SI p. 5
- **Caption**: "Zoom in of the elements of the training output weight matrix for the forecasting task. The red (blue) bars indicate terms that are found (not found) directly in the vector field."
- **Screenshot**: supplementary_figure3.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium (larger bars are clipped at the panel edges by design)
- **Plot kind**: horizontal bar chart, three panels, same 28 rows as Supplementary Figure 2
- **Axes**: X = [W_out]_x (linear, clipped to ≈±0.2), [W_out]_y (linear, clipped to ≈±0.3), [W_out]_z (linear, clipped to ≈±0.07); Y = feature label (categorical)

## Values (≈ read from the plot; small bars that are not readable in Supplementary Figure 2)
Bars that run off the panel edge are listed as "clipped"; read them from Supplementary Figure 2.

| Feature | [W_out]_x | [W_out]_y | [W_out]_z |
|---|---|---|---|
| c | ≈0 | ≈0 | ≈0 |
| x(t) | clipped (red) | clipped (red) | ≈+0.008 |
| y(t) | clipped (red) | ≈−0.095 (red) | ≈+0.057 |
| z(t) | clipped | ≈−0.25 | ≈−0.045 (red) |
| y(t−dt) | clipped | ≈0 | ≈−0.065 |
| z(t−dt) | clipped | ≈+0.23 | ≈−0.02 |
| x(t)y(t) | ≈−0.025 | ≈−0.095 | clipped (red) |
| x(t)z(t) | ≈−0.02 | ≈+0.21 (red) | ≈+0.031 |
| x(t)y(t−dt) | ≈−0.035 | ≈−0.12 | clipped |
| x(t)z(t−dt) | ≈+0.004 | ≈−0.29 | ≈−0.03 |
| y(t)y(t) | ≈+0.004 | ≈+0.008 | ≈+0.041 |
| y(t)z(t) | ≈0 | ≈−0.045 | ≈−0.004 |
| y(t)x(t−dt) | ≈+0.015 | ≈+0.07 | clipped |
| y(t)y(t−dt) | ≈0 | ≈+0.013 | ≈−0.027 |
| y(t)z(t−dt) | ≈0 | ≈+0.045 | ≈+0.002 |
| z(t)z(t) | ≈+0.004 | ≈+0.008 | ≈−0.013 |
| z(t)x(t−dt) | ≈+0.012 | ≈−0.19 | ≈−0.024 |
| z(t)y(t−dt) | ≈0 | ≈−0.01 | ≈−0.004 |
| z(t)z(t−dt) | ≈0 | ≈0 | ≈+0.018 |
| x(t−dt)x(t−dt) | ≈+0.07 | ≈+0.27 | ≈−0.052 |
| x(t−dt)y(t−dt) | ≈+0.022 | ≈+0.095 | clipped |
| x(t−dt)z(t−dt) | ≈0 | ≈+0.23 | ≈+0.022 |
| y(t−dt)y(t−dt) | ≈−0.003 | ≈0 | ≈−0.041 |
| y(t−dt)z(t−dt) | ≈0 | ≈+0.02 | ≈+0.002 |
| z(t−dt)z(t−dt) | ≈−0.003 | ≈−0.004 | ≈−0.009 |

## Trend summary
At the zoomed scale nearly every one of the 28 features carries a visibly non-zero weight in at least one column; only the constant c is ≈0 in all three columns. The paper notes that «Some of the components of Wout are quite small, suggesting that several features can be removed» (Discussion); no pruning experiment is reported.
- **Supports**: C08
