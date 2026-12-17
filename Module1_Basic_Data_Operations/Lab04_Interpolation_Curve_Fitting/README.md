# Lab 04: Interpolation and Least-Squares Curve Fitting

**Module:** 1 (CO2)  
**How to Run:** `python -m Module1_Basic_Data_Operations.Lab04_Interpolation_Curve_Fitting.lab04_starter`

Real lab measurements always contain small experimental scatter. Instead of connecting noisy dots blindly, we either **interpolate** carefully between reliable table entries or **fit** a physical law (like $x(t) = x_0 + v_0 t + \frac{1}{2}a t^2$) using least squares.

## 1. The Equations Behind Least Squares

To fit a straight line $y = m x + c$ to $N$ points $(x_i, y_i)$:
$$m = \frac{N\sum x_i y_i - (\sum x_i)(\sum y_i)}{N\sum x_i^2 - (\sum x_i)^2}, \qquad c = \frac{\sum y_i - m\sum x_i}{N}$$

More generally, to fit a polynomial $y = \sum_{k=0}^{d} a_k x^k$, minimizing the sum of squared errors gives the linear system $M \mathbf{a} = \mathbf{b}$ where $M_{jk} = \sum_i x_i^{j+k}$ and $b_j = \sum_i x_i^j y_i$.

## 2. Worked Example and Reference Plot

Running `lab04_starter.py` loads [experimental_motion.csv](../../data/experimental_motion.csv), fits both a line and a parabola, and plots the residuals so you can see immediately why a quadratic model fits accelerated motion:

![Lab 04 Reference Plot](../../assets/figures/lab04_example.png)

## 3. Your Coding Tasks in `lab04_starter.py`

1. `linear_fit_scratch(x, y)`: Compute `(m, c, sse)` directly from the summation formulas (without `np.polyfit`).
2. `linear_interpolate(x, y, x_query)`: Implement piecewise linear interpolation for sorted `x`.
3. `polynomial_fit_scratch(x, y, degree)`: Build and solve the $(d+1)\times(d+1)$ normal system for any polynomial degree.

## 4. Extra Practice Problems

1. **Pulley Law:** Fit $P = mW + c$ to $(W, P) = [(50, 12), (70, 15), (100, 21), (120, 25)]$ and predict $P$ at $W = 150\text{ kg-wt}$.
2. **Comparing Line vs. Parabola:** Fit $(t, v) = [(1, 1.05), (2, 2.10), (3, 3.85), (4, 8.30), (5, 13.0)]$ with degree 1 and degree 2, and compare their SSE values.
3. **Table Lookup:** Given $(x, f(x)) = [(1.0, 3.49), (1.4, 4.82), (1.8, 5.96), (2.2, 6.50)]$, compare $f(1.6)$ from linear interpolation vs. a quadratic fit.
