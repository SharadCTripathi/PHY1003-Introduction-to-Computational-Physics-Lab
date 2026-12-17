# Lab 04: Data Interpolation and Least-Squares Curve Fitting

**Module:** 1 (CO2)  
**Run:** `python -m Module1_Basic_Data_Operations.Lab04_Interpolation_Curve_Fitting.lab04_starter`

## 1. Physics and Mathematical Background

Experimental physics produces discrete data points $(x_i, y_i)$ with measurement noise. To estimate values between measurements or extract physical constants (such as acceleration $a$ from $x(t) = x_0 + v_0 t + \frac{1}{2}a t^2$), we use interpolation and least-squares regression.

For a linear fit $y = m x + c$:
$$m = \frac{N\sum x_i y_i - (\sum x_i)(\sum y_i)}{N\sum x_i^2 - (\sum x_i)^2}, \qquad c = \frac{\sum y_i - m\sum x_i}{N}$$

For a polynomial of degree $d$, $y = \sum_{k=0}^{d} a_k x^k$, minimizing $\sum_i (y_i - y(x_i))^2$ yields the normal system $M \mathbf{a} = \mathbf{b}$ with $M_{jk} = \sum_i x_i^{j+k}$ and $b_j = \sum_i x_i^j y_i$.

## 2. Worked Demonstration and Reference Plot

The worked example loads [experimental_motion.csv](../../data/experimental_motion.csv), compares 1st-order and 2nd-order polynomial fits, and plots both the fitted curves and their residuals.

![Lab 04 Reference Plot](../../assets/figures/lab04_example.png)

## 3. Coding Tasks in `lab04_starter.py`

1. `linear_fit_scratch(x, y)`: Compute `(m, c, sse)` directly from the normal-equation sums.
2. `linear_interpolate(x, y, x_query)`: Perform piecewise linear interpolation for sorted `x`.
3. `polynomial_fit_scratch(x, y, degree)`: Construct and solve the $(d+1)\times(d+1)$ normal equations for any polynomial degree.

## 4. Additional Practice Problems

1. **Pulley Load Law:** Fit $P = mW + c$ to $(W, P) = [(50, 12), (70, 15), (100, 21), (120, 25)]$ and predict $P$ at $W = 150\text{ kg-wt}$.
2. **Velocity Fitting:** Fit $v(t) = a_0 + a_1 t$ to $(t, v) = [(1, 1.05), (2, 2.10), (3, 3.85), (4, 8.30), (5, 13.0)]$ and compare against a quadratic fit using SSE.
3. **Missing Value Interpolation:** Given $(x, f(x)) = [(1.0, 3.49), (1.4, 4.82), (1.8, 5.96), (2.2, 6.50)]$, compute $f(1.6)$ via piecewise linear interpolation and quadratic fitting.
