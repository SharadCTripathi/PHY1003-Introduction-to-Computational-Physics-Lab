# Tutorial 03: Numerical Methods and Statistical Analysis

Work through these five warm-up exercises before starting Labs 09–14:

1. **Coin Tosses & PDFs:** Suppose you toss a fair coin 12 times. Calculate $P(4 \le H \le 7)$ using the Binomial formula and compare it with the Normal approximation. Also, explain why a continuous Probability Density Function (PDF) can take values greater than $1$ without breaking probability rules.
2. **Error Propagation:** If you want the cross-sectional area of a circular rod to be accurate within $0.2\%$, how accurately must you measure its diameter?
3. **Finite Differences by Hand:** Given $f(1.0)=1.0$, $f(1.05)=1.02470$, $f(1.10)=1.04881$, and $f(1.15)=1.07238$, estimate $f'(1.10)$ using Forward, Backward, and Central differences.
4. **Simpson's 1/3 Rule:** Write the algorithm for Simpson's 1/3 rule and apply it with $N = 6$ to estimate $\int_0^6 \frac{dx}{1+x^2}$.
5. **Root Finding & ODE Stepping:** Carry out 3 iterations of Newton-Raphson for $x^4 - x - 10 = 0$ starting at $x_0 = 2.0$, and take 3 Euler steps ($h = 0.1$) for $dy/dx + 2y = x^3 + e^{-2x}$ with $y(0) = 1$.
