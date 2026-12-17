# Tutorial 01 – Fundamentals, Data Taxonomy & Curve Fitting Algorithms

Complete these pen-and-paper exercises **before** opening your editor for Labs 01–04.

1. **Flowchart Design:** Draw a structured flowchart using `if` statements, loops, and functions to compute permutation $P(n, r) = \frac{n!}{(n-r)!}$ and validate $0 \le r \le n$.
2. **Compiler vs. Interpreter:** Compare compilation and interpretation with one concrete advantage and disadvantage of each; note how Python executes bytecode.
3. **Data Classification:** Classify each variable as **Qualitative (Nominal / Ordinal)** or **Numerical (Discrete / Continuous)** and state which plot suits it best:
   - Batch code (`A1`, `B1`, `C1`)
   - Lab confidence rating (`Low`, `Medium`, `High`)
   - Number of pendulum swings counted (`1, 2, 3, ...`)
   - Measured oscillation period $T$ in seconds (`1.42, 1.45, ...`)
4. **Taylor Truncation Error:** Write the Maclaurin expansion for $\cos(x)$ up to $n=4$ terms and compute the absolute & percentage error at $x = \pi/3$.
5. **Least-Squares Normal Equations:** Derive the $2 \times 2$ normal equations for fitting $y = m x + c$ to $N$ points $(x_i, y_i)$ and verify by hand on $(1, 2), (2, 3), (3, 5), (4, 7)$. Also write the $3 \times 3$ normal system for a second-order polynomial $y = a_0 + a_1 x + a_2 x^2$.
6. **Plotting Script Practice:** Write a short Python script on paper using `matplotlib.pyplot` to plot two experimental time-series curves with labeled axes and a legend.
