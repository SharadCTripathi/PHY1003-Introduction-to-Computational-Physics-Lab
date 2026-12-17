# Lab 11: Numerical Differentiation and Integration

**Module:** 3 (CO1, CO2, CO3) — *Syllabus Hands-On Session 1*  
**Run:** `python -m Module3_Mathematical_Physics_II.Lab11_Numerical_Diff_Integration.lab11_starter`

## 1. Physics and Mathematical Background

Numerical derivatives and definite integrals allow velocity, acceleration, work, and flux to be computed from discrete measurements or non-elementary functions:
- **Finite differences:**
  - Forward: $f'(x) \approx \frac{f(x+h) - f(x)}{h}$ ($\mathcal{O}(h)$)
  - Backward: $f'(x) \approx \frac{f(x) - f(x-h)}{h}$ ($\mathcal{O}(h)$)
  - Central: $f'(x) \approx \frac{f(x+h) - f(x-h)}{2h}$ ($\mathcal{O}(h^2)$)
- **Quadrature:** Composite trapezoidal rule ($\mathcal{O}(h^2)$) and Simpson's 1/3 rule ($\mathcal{O}(h^4)$, requiring an even number of subintervals $N$).

## 2. Worked Demonstration and Reference Plot

The worked example demonstrates discrete differentiation on tabulated data and plots both the finite-difference truncation/round-off U-curve and shaded quadrature area for $\int_0^1 \frac{x^2}{1+x^3}\,dx$.

![Lab 11 Reference Plot](../../assets/figures/lab11_example.png)

## 3. Coding Tasks in `lab11_starter.py`

1. `diff_forward`, `diff_backward`, `diff_central`: Implement all three difference formulas.
2. `trapezoidal_rule(f, a, b, n)` and `simpson_one_third(f, a, b, n)`: Integrate arbitrary scalar functions.
3. Step-size scaling verification for $\frac{d}{dx}\cos(x)$ at $x = \pi/3$.

## 4. Additional Practice Problems

1. **Lorentzian Integral:** Evaluate $\int_0^6 \frac{dx}{1+x^2}$ using Trapezoidal and Simpson's 1/3 rules with $N = 6, 12, 24$ and compare against $\arctan(6)$.
2. **Logarithmic Integral:** Evaluate $\int_4^{5.2} \ln(x)\,dx$ with step size $h = 0.1$ using two quadrature methods and compare errors.
3. **Experimental Kinematics:** Differentiate `position_m` in [experimental_motion.csv](../../data/experimental_motion.csv) using central differences and compare against `velocity_m_s`.
