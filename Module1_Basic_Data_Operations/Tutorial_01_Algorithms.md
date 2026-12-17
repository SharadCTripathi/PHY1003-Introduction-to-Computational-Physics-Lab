# Tutorial 01: Warm-Up Algorithms and Curve Fitting

Before you open your editor for Labs 01–04, take a notebook and pen and work through these five short exercises. Writing the logic on paper first makes coding much faster.

1. **Draw a Flowchart for $P(n, r)$:** Sketch a clean flowchart using `if` checks, a loop, and a function to compute $P(n, r) = \frac{n!}{(n-r)!}$ while verifying $0 \le r \le n$.
2. **How Code Runs:** Explain in your own words how a compiler differs from an interpreter, give one strength and one limitation of each, and note how Python executes your script.
3. **Classify Your Variables:** Label each of the following as **Qualitative (Nominal or Ordinal)** or **Quantitative (Discrete or Continuous)**, and choose the best chart to display it:
   - Lab batch (`A1`, `B1`, `C1`)
   - Confidence rating (`Low`, `Medium`, `High`)
   - Number of pendulum oscillations counted (`1, 2, 3, ...`)
   - Measured oscillation period $T$ in seconds (`1.42, 1.45, ...`)
4. **Taylor Series by Hand:** Write the first $n = 4$ terms of $\cos(x)$ around $x = 0$, and calculate the absolute and percentage error at $x = \pi/3$.
5. **Derive the Fitting Equations:** Derive the $2 \times 2$ normal equations for fitting $y = m x + c$ to $N$ points $(x_i, y_i)$ and test your formula by hand on $(1, 2), (2, 3), (3, 5), (4, 7)$. Next, write down the $3 \times 3$ normal equations for a quadratic curve $y = a_0 + a_1 x + a_2 x^2$.
6. **Quick Plotting Script:** On paper, write a short Python script using `matplotlib.pyplot` to plot two experimental curves over time with labeled axes, a title, and a legend.
