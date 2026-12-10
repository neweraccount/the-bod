# Supplementary Figure 4: Output weights W_out for the Lorenz63 inference task
- **Source**: Supplementary Figure 4, Supplementary Note 2 ("Inference Task"), SI p. 6
- **Caption**: "(left) Elements and (right) a zoom in of the elements of the training output weight matrix for the inference task."
- **Screenshot**: supplementary_figure4.png
- **Figure type**: quantitative_plot
- **Extraction method**: digitized_estimate
- **Reading confidence**: medium (left panel: c only is readable; right panel: bars read against gridlines at ±0.25)
- **Plot kind**: horizontal bar chart, two panels (full and zoom), 45 rows (c, 8 linear, 36 quadratic in x and y taps at t, t−5dt, t−10dt, t−15dt)
- **Axes**: Left X = [W_out] (linear, ≈0 to 3.5); right X = [W_out] (linear, clipped to ≈±0.25); Y = feature label (categorical)

## Values (≈ read from the plot)
| Feature | W_out |
|---|---|
| c | ≈+3.65 (left panel) |
| Linear terms x, y at all four taps | ≈0 (no visible bars in the zoom) |
| x(t)x(t) | ≈+0.10 |
| x(t)y(t) | ≈−0.01 |
| x(t)x(t−5dt) | ≈−0.10 |
| x(t)y(t−5dt) | ≈+0.22 |
| x(t)x(t−10dt) | ≈+0.03 |
| y(t)x(t−5dt) | ≈+0.075 |
| y(t)y(t−5dt) | ≈−0.11 |
| x(t−5dt)x(t−5dt) | ≈+0.06 |
| x(t−5dt)x(t−10dt) | ≈+0.23 |
| x(t−5dt)y(t−10dt) | ≈−0.05 |
| y(t−5dt)x(t−10dt) | ≈−0.19 |
| y(t−5dt)y(t−10dt) | ≈+0.055 |
| x(t−10dt)x(t−15dt) | ≈+0.095 |
| x(t−10dt)y(t−15dt) | ≈−0.025 |
| y(t−10dt)x(t−15dt) | ≈−0.08 |
| y(t−10dt)y(t−15dt) | ≈+0.025 |

Remaining quadratic rows are small (|value| ≲ 0.02) at the zoom scale.

## Trend summary
The constant dominates, which the paper attributes to z's offset: «The largest component of Wout is the constant term c. It can be explained by the fact that z has a considerable offset ... although all the other Wout components are non-zero and contribute for the final output to some extent». *ARA reading*: the linear taps carry ≈0 weight, so the inferred z is built from the constant plus products of x and y taps, several of which mix different delays (e.g. x(t−5dt)x(t−10dt), y(t−5dt)x(t−10dt)). Script: `LorenzPredictZQuadraticNVARtimedelayWout-RK23.py` (see src/artifacts.md).
- **Supports**: C09
