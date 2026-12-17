# Lab 14: Introduction to Partial Differential Equations

**Module:** 3 (CO1, CO2, CO3)  
**Run:** `python -m Module3_Mathematical_Physics_II.Lab14_Introduction_to_PDEs.lab14_starter`

## 1. Physics and Mathematical Background

Partial differential equations govern spatial-temporal fields in physics:
- **1D Heat / Diffusion Equation:** $\frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}$. Using FTCS (Forward-Time Central-Space) discretization:
  $$u_i^{n+1} = u_i^n + r \left(u_{i+1}^n - 2u_i^n + u_{i-1}^n\right), \qquad r = \frac{\alpha \Delta t}{\Delta x^2}$$
  Numerical stability requires the CFL condition $r \le \frac{1}{2}$.
- **2D Laplace Equation:** $\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0$ describes steady-state electrostatic potential $V(x, y)$ via iterative Jacobi relaxation: $V_{i,j}^{\text{new}} = \frac{1}{4}(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1})$.

## 2. Worked Demonstration and Reference Plot

The worked example integrates the 1D heat equation on a rod of length $L = 1\text{ m}$ with grounded ends ($u(0,t)=u(1,t)=0$) and plots temperature profiles at four snapshots alongside the exact analytical decay.

![Lab 14 Reference Plot](../../assets/figures/lab14_example.png)

## 3. Coding Tasks in `lab14_starter.py`

1. `heat_1d_explicit(nx, nt, alpha, length, dt)`: Implement the FTCS heat solver with CFL stability validation ($r \le 0.5$).
2. `laplace_2d_jacobi(nx, ny, tol, max_iter)`: Solve the 2D electrostatic potential inside a square box whose top wall is held at $100\text{ V}$.

## 4. Additional Practice Problems

1. **CFL Instability Test:** Deliberately choose $\Delta t$ so that $r = 0.55 > 0.5$ and observe the alternating checkerboard instability grow exponentially.
2. **Electrostatic Capacitance Box:** Modify `laplace_2d_jacobi` so two opposite walls are held at $+100\text{ V}$ and $-100\text{ V}$, and plot equipotential contours plus electric field lines $\vec{E} = -\nabla V$.
3. **Gauss-Seidel Speedup:** Update the 2D Laplace solver in-place (Gauss-Seidel) and compare iteration counts against Jacobi to reach `tol = 1e-5`.
