# Lab 13: Solving Ordinary Differential Equations (Euler and RK4)

**Module:** 3 (CO1, CO2, CO3)  
**Run:** `python -m Module3_Mathematical_Physics_II.Lab13_Solving_ODEs.lab13_starter`

## 1. Physics and Mathematical Background

Initial value problems $\frac{dy}{dx} = f(x, y)$ with $y(x_0) = y_0$ model radioactive decay, Newton's law of cooling, RC circuits, and particle dynamics:
- **Euler's method:** $y_{n+1} = y_n + h f(x_n, y_n)$ (first-order global error $\mathcal{O}(h)$).
- **Fourth-order Runge-Kutta (RK4):** Computes four slope stages ($k_1, k_2, k_3, k_4$) per step to achieve $\mathcal{O}(h^4)$ global accuracy.

## 2. Worked Demonstration and Reference Plot

The worked example solves $\frac{dy}{dx} = x + y$ with $y(0) = 1$, comparing coarse-step Euler against RK4 and the exact solution $y(x) = 2e^x - x - 1$.

![Lab 13 Reference Plot](../../assets/figures/lab13_example.png)

## 3. Coding Tasks in `lab13_starter.py`

1. `euler_ode(f, x0, y0, x_end, h)`: Implement Euler integration from scratch.
2. `rk4_ode(f, x0, y0, x_end, h)`: Implement classical RK4 from scratch.
3. Verify global error scaling across step sizes $h \in \{0.2, 0.1, 0.05, 0.025\}$.

## 4. Additional Practice Problems

1. **Driven Linear ODE:** Solve $\frac{dy}{dx} + 2y = x^3 + e^{-2x}$ with $y(0) = 1$ at $x = 0.1, 0.2, 0.3$ using $h = 0.1$ and compare Euler against RK4.
2. **Radioactive Decay:** Simulate $\frac{dN}{dt} = -\lambda N$ for $N(0) = 1000$, $\lambda = 0.25\text{ s}^{-1}$ over $t \in [0, 15]\text{ s}$ and determine the numerical half-life.
3. **Newton Cooling:** Solve $\frac{dT}{dt} = -k(T - T_{\text{env}})$ for coffee cooling from $90^\circ\text{C}$ in a $25^\circ\text{C}$ room ($k = 0.08\text{ min}^{-1}$).
