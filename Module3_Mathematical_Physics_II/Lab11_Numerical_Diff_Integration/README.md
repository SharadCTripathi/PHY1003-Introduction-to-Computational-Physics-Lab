# Lab 11: Numerical Differentiation and Integration

**Module:** 3 (CO1, CO2, CO3) - *Syllabus Hands-On Session 1*  
**How to Run:** `python -m Module3_Mathematical_Physics_II.Lab11_Numerical_Diff_Integration.lab11_starter`

When we only have discrete data points—or an integral that cannot be solved in closed form—we turn to finite differences and numerical quadrature. This lab also demonstrates a classic numerical lesson: making step size $h$ *too* small eventually makes round-off error worse!

## 1. The Formulas We Implement

- **Finite Differences:**
  - Forward: $f'(x) \approx \frac{f(x+h) - f(x)}{h}$ (accuracy $\mathcal{O}(h)$)
  - Backward: $f'(x) \approx \frac{f(x) - f(x-h)}{h}$ (accuracy $\mathcal{O}(h)$)
  - Central: $f'(x) \approx \frac{f(x+h) - f(x-h)}{2h}$ (accuracy $\mathcal{O}(h^2)$)
- **Quadrature:** Composite trapezoidal rule ($\mathcal{O}(h^2)$) and Simpson's 1/3 rule ($\mathcal{O}(h^4)$, which requires an even number of subintervals $N$).

## 2. Worked Example and Reference Plot

Run `lab11_starter.py` to see the classic U-shaped error curve (truncation error falling on the right, round-off error rising on the left) alongside the shaded integral $\int_0^1 \frac{x^2}{1+x^3}\,dx$:

![Lab 11 Reference Plot](../../assets/figures/lab11_example.png)

## 3. Your Coding Tasks in `lab11_starter.py`

1. `diff_forward`, `diff_backward`, `diff_central`: Implement all three finite-difference functions.
2. `trapezoidal_rule(f, a, b, n)` and `simpson_one_third(f, a, b, n)`: Write both integrators from scratch (make sure `simpson_one_third` checks that `n` is even!).

## 4. Extra Practice Problems

1. **Lorentzian Integral:** Evaluate $\int_0^6 \frac{dx}{1+x^2}$ using Trapezoidal and Simpson's 1/3 rules with $N = 6, 12, 24$ and compare against $\arctan(6)$.
2. **Logarithmic Integral:** Evaluate $\int_4^{5.2} \ln(x)\,dx$ at step size $h = 0.1$ using two methods and compare their errors.
3. **Differentiating Motion Data:** Differentiate `position_m` in [experimental_motion.csv](../../data/experimental_motion.csv) with central differences and plot it against `velocity_m_s`.
