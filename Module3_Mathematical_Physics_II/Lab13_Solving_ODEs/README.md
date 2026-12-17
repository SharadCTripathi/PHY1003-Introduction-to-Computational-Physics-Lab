# Lab 13: Solving Ordinary Differential Equations (Euler and RK4)

**Module:** 3 (CO1, CO2, CO3)  
**How to Run:** `python -m Module3_Mathematical_Physics_II.Lab13_Solving_ODEs.lab13_starter`

Differential equations govern nearly every time-evolving system in physics—radioactive decay, cooling, circuits, and mechanics. Today you will write both Euler's method and fourth-order Runge-Kutta (RK4) from scratch and compare their accuracy.

## 1. Stepping Forward in Time

Given $\frac{dy}{dx} = f(x, y)$ and $y(x_0) = y_0$:
- **Euler's Method:** Takes a single slope at the start of the step, $y_{n+1} = y_n + h f(x_n, y_n)$ (error $\mathcal{O}(h)$).
- **RK4:** Evaluates four weighted slopes ($k_1, k_2, k_3, k_4$) across the interval to achieve $\mathcal{O}(h^4)$ accuracy—hundreds of times more accurate at the same step size $h$.

## 2. Worked Example and Reference Plot

Run `lab13_starter.py` to solve $\frac{dy}{dx} = x + y$, $y(0) = 1$ with a coarse step $h = 0.2$ and see how visibly Euler drifts below the exact curve while RK45 tracks it closely:

![Lab 13 Reference Plot](../../assets/figures/lab13_example.png)

## 3. Your Coding Tasks in `lab13_starter.py`

1. `euler_ode(f, x0, y0, x_end, h)`: Implement Euler integration from scratch.
2. `rk4_ode(f, x0, y0, x_end, h)`: Implement classical 4th-order Runge-Kutta from scratch.

## 4. Extra Practice Problems

1. **Step-Size Convergence:** Plot global error $|y_{\text{num}}(1) - y_{\text{exact}}(1)|$ vs. $h \in \{0.2, 0.1, 0.05, 0.025\}$ on a log-log plot for Euler and RK4.
2. **Driven First-Order ODE:** Solve $\frac{dy}{dx} + 2y = x^3 + e^{-2x}$, $y(0) = 1$ at $x = 0.1, 0.2, 0.3$ using $h = 0.1$.
3. **Radioactive Decay & Cooling:** Simulate $\frac{dN}{dt} = -\lambda N$ ($N_0 = 1000, \lambda = 0.25\text{ s}^{-1}$) and Newton's cooling $\frac{dT}{dt} = -k(T - 25)$.
