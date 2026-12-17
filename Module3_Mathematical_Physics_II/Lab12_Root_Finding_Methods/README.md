# Lab 12: Root Finding Methods for Non-Linear Equations

**Module:** 3 (CO1, CO2, CO3)  
**Run:** `python -m Module3_Mathematical_Physics_II.Lab12_Root_Finding_Methods.lab12_starter`

## 1. Physics and Mathematical Background

Finding roots $f(x) = 0$ arises when solving transcendental equations in quantum mechanics, Kepler's orbital equation, and projectile target constraints:
- **Bisection method:** Guaranteed convergence if $f(a)f(b) < 0$, halving the bracket width at every step ($\mathcal{O}(2^{-n})$).
- **Newton-Raphson method:** Quadratic convergence using tangent lines: $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$, requiring a good initial guess and $f'(x_n) \neq 0$.
- **Hybrid guarded method:** Combines bracket safety with Newton speed.

## 2. Worked Demonstration and Reference Plot

The worked example plots $f(x) = \cos(x) - x$ and $g(x) = x^4 - x - 10$, marking their zero crossings and comparing Bisection vs. Newton-Raphson convergence rates.

![Lab 12 Reference Plot](../../assets/figures/lab12_example.png)

## 3. Coding Tasks in `lab12_starter.py`

1. `bisection_root(f, a, b, tol, max_iter)`: Return `(root, iterations)`.
2. `newton_raphson_root(f, df, x0, tol, max_iter)`: Implement Newton-Raphson with zero-derivative safety.
3. `safe_hybrid_root(f, df, a, b, tol, max_iter)`: Combine Bisection and Newton-Raphson inside a bracket.

## 4. Additional Practice Problems

1. **Square Root Solver:** Find $\sqrt{2}$ and $\sqrt{35}$ by solving $x^2 - 2 = 0$ and $x^2 - 35 = 0$ to 8 decimal places.
2. **Transcendental Equation:** Find the real root of $x e^x - 2 = 0$ on $[0.5, 1.5]$ and print an iteration table showing $|x_n - x_{n-1}|$.
3. **Planck Peak Condition:** Solve $5(1 - e^{-x}) = x$ numerically on $[3.0, 6.0]$ to determine Wien's displacement law constant.
