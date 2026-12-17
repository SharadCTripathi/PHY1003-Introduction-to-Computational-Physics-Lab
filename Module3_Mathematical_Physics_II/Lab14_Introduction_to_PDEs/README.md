# Lab 14: Introduction to Partial Differential Equations

**Module:** 3 (CO1, CO2, CO3)  
**How to Run:** `python -m Module3_Mathematical_Physics_II.Lab14_Introduction_to_PDEs.lab14_starter`

Unlike ODEs where quantities depend on just time $t$, partial differential equations describe fields that vary across *both* space and time—like heat spreading along a metal rod or electrostatic potential inside a box.

## 1. Two Foundational PDEs

- **1D Heat Diffusion ($\frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}$):** Advancing forward in time and central in space gives
  $$u_i^{n+1} = u_i^n + r \left(u_{i+1}^n - 2u_i^n + u_{i-1}^n\right), \qquad r = \frac{\alpha \Delta t}{\Delta x^2}$$
  For the solution to remain stable, we must keep $r \le \frac{1}{2}$ (the CFL stability limit).
- **2D Laplace Equation ($\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0$):** At steady state, each interior grid point equals the average of its four nearest neighbors: $V_{i,j}^{\text{new}} = \frac{1}{4}(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1})$.

## 2. Worked Example and Reference Plot

Run `lab14_starter.py` to watch an initial sine temperature profile $u(x, 0) = \sin(\pi x/L)$ cool smoothly toward zero along a $1\text{ m}$ rod:

![Lab 14 Reference Plot](../../assets/figures/lab14_example.png)

## 3. Your Coding Tasks in `lab14_starter.py`

1. `heat_1d_explicit(nx, nt, alpha, length, dt)`: Implement the 1D FTCS solver and enforce $r \le 0.5$.
2. `laplace_2d_jacobi(nx, ny, tol, max_iter)`: Solve for the steady-state electrostatic potential inside a grounded box whose top wall is at $100\text{ V}$.

## 4. Extra Practice Problems

1. **Watch Instability Happen:** Choose $\Delta t$ slightly above the stability limit ($r = 0.55$) and observe how fast numerical oscillations blow up.
2. **Parallel-Plate Capacitor Box:** Set opposite walls to $+100\text{ V}$ and $-100\text{ V}$ in `laplace_2d_jacobi` and plot equipotential contours.
3. **Gauss-Seidel Acceleration:** Update $V_{i,j}$ in-place instead of using a separate copy and compare how many fewer iterations it needs.
