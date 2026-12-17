# Lab 12: Solving Non-Linear Equations (Root Finding)

**Module:** 3 (CO1, CO2, CO3)  
**How to Run:** `python -m Module3_Mathematical_Physics_II.Lab12_Root_Finding_Methods.lab12_starter`

Many equations in physics—like $x = \cos(x)$ or Wien's law—cannot be rearranged algebraically to isolate $x$. Today we build two classic root finders and combine them into a fast, fail-safe solver.

## 1. Two Complementary Methods

- **Bisection Method:** If $f(a)$ and $f(b)$ have opposite signs, a root is guaranteed inside $[a, b]$. Cutting the interval in half each step always converges, though steadily ($\mathcal{O}(2^{-n})$).
- **Newton-Raphson Method:** Uses the tangent slope $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ to jump rapidly toward the root (quadratic convergence), provided $f'(x_n) \neq 0$ and the starting guess is reasonable.
- **Hybrid Solver:** Tries Newton-Raphson first, and falls back to a Bisection step whenever Newton tries to jump outside $[a, b]$.

## 2. Worked Example and Reference Plot

Run `lab12_starter.py` to plot the crossing of $f(x) = \cos(x) - x = 0$ and watch Newton-Raphson reach machine precision in just 5 iterations while Bisection takes 15:

![Lab 12 Reference Plot](../../assets/figures/lab12_example.png)

## 3. Your Coding Tasks in `lab12_starter.py`

1. `bisection_root(f, a, b, tol, max_iter)`: Return `(root, iterations)`.
2. `newton_raphson_root(f, df, x0, tol, max_iter)`: Implement Newton-Raphson with zero-derivative protection.
3. `safe_hybrid_root(f, df, a, b, tol, max_iter)`: Combine Bisection safety with Newton speed.

## 4. Extra Practice Problems

1. **Square Roots Without `sqrt`:** Solve $x^2 - 2 = 0$ and $x^2 - 35 = 0$ to 8 decimal places.
2. **Iteration Table:** Solve $x e^x - 2 = 0$ on $[0.5, 1.5]$ and print each iteration's $x_n$, $f(x_n)$, and $|x_n - x_{n-1}|$.
3. **Wien's Displacement Law:** Solve $5(1 - e^{-x}) = x$ numerically on $[3.0, 6.0]$.
