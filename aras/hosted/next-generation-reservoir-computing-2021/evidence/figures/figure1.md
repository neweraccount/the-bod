# Figure 1: A traditional RC is implicit in an NG-RC
- **Source**: Figure 1, Introduction, paper p. 2
- **Caption**: "A traditional RC is implicit in an NG-RC. (top) A traditional RC processes time-series data associated with a strange attractor (blue, middle left) using an artificial recurrent neural network. The forecasted strange attractor (red, middle right) is a linear weight of the reservoir states. (bottom) The NG-RC performs a forecast using a linear weight of time-delay states (two times shown here) of the time series data and nonlinear functionals of this data (quadratic functional shown here)."
- **Screenshot**: figure1.png
- **Figure type**: diagram
- **Extraction method**: visual_description
- **Reading confidence**: high

## Visual description
- **Components**: (left) "ground truth dynamics": x, y, z time series with samples at t_i, t_{i+1} (top) and t_{i−1}, t_i, t_{i+1} (bottom), and a blue 3-D Lorenz attractor. (top box) "Traditional Reservoir Computer": input vector X_i = [x_i, y_i, z_i] → blue input weights W → "Reservoir" (green nodes r_{1,i}, r_{2,i}, r_{3,i}, … with connectivity A) → state vector r_i = [r_{1,i} … r_{N,i}] → red W_out r_{i+1} = Y_{i+1} = [x_{f,i+1}, y_{f,i+1}, z_{f,i+1}]; update equation r_{i+1} = (1 − γ) r_i + γ f(A r_i + W X_i + b) printed below. (bottom box) "Next Generation Reservoir Computer": O_lin,i = [x_i, x_{i−1}, y_i, y_{i−1}, z_i, z_{i−1}] → arrows to O_nonlin,i = [x_i x_i, x_i x_{i−1}, x_i y_i, …, x_{i−1}x_{i−1}, x_{i−1}y_i, …, z_i z_{i−1}, z_{i−1}z_{i−1}] → red W_out [O_lin,i; O_nonlin,i] (= O_total,i) = Y_{i+1}. (right) "forecasted dynamics": x_f, y_f, z_f time series with red predicted points at t_{i+1} and a red 3-D forecast attractor.
- **Connections**: dashed arrows from both boxes' corners point to/from the label «Exact equivalence RC=NVAR=NG-RC in Ref. (18)» between the panels; blue arrows feed observations in, red arrows carry forecasts out; vertical arrows link the attractors to their time series.
- **Annotations**: blue = observed/true data and input weights; red = trained output weights W_out and forecasts; green = reservoir nodes. The NG-RC box has no reservoir. The constant term c of Eq. 9 is not drawn.
- **What it conveys**: The NG-RC replaces the random recurrent reservoir with time-delay copies of the input plus their nonlinear (quadratic) products, keeping only the trained linear readout; ref. 18 makes the two exactly equivalent. Mirrored in [logic/solution/architecture.md](../../logic/solution/architecture.md).
- **Note**: The Peer Review File (pp. 8, 11) records that an earlier version of this figure mislabelled t_{i−1} as t_{i+1} and cited the wrong reference; both were fixed in the published figure.
- **Supports**: C01 (illustrates the method; no measured values)
