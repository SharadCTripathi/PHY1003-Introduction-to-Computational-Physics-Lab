# Lab 21: Simple Harmonic Motion and Numerical Integrator Stability

**Module:** 5 (CO1, CO2, CO3, CO4) — *Syllabus Hands-On Session 4*  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab21_Simple_Harmonic_Motion.lab21_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab21_Simple_Harmonic_Motion/lab21_simulation.ipynb`

## 1. Physics and Mathematical Background

A spring-mass oscillator obeys Hooke's law $\ddot{x} = -\omega^2 x$ where $\omega = \sqrt{k / m}$ and period $T = 2\pi/\omega$:
$$x(t) = A\cos(\omega t + \phi), \qquad v(t) = -A\omega\sin(\omega t + \phi), \qquad a(t) = -\omega^2 x(t)$$
Notice that velocity leads displacement by $\pi/2$, and acceleration is out of phase with displacement by $\pi$.

When integrating numerically, explicit **Forward Euler** artificially pumps energy into oscillatory systems, whereas **Symplectic Euler-Cromer** (`v` updated before `x`) preserves bounded energy indefinitely.

## 2. Worked Demonstration and Reference Plot

The worked example plots $x(t), v(t), a(t)$ over two periods alongside the energy drift comparison between Forward Euler and Symplectic Euler-Cromer.

![Lab 21 Reference Plot](../../assets/figures/lab21_example.png)

## 3. Coding Tasks in `lab21_solver.py`

1. `shm_analytic(mass, k, x0, v0, t)`: Return analytical `(x, v, a)` arrays.
2. `parallel_springs_summary(mass, k1, k2, x0, t_eval)`: Compute effective $\omega$, period $T$, and displacement for parallel springs.
3. `shm_euler_and_cromer(omega, x0, v0, dt, t_max, method)`: Implement both integrators and compare long-time energy stability.

## 4. Additional Practice Problems

1. **Series vs. Parallel Springs:** Compare the oscillation period of $m = 2\text{ kg}$ attached to $k_1 = 100\text{ N/m}$ and $k_2 = 200\text{ N/m}$ in parallel ($k_{\text{eff}} = k_1 + k_2$) vs. series ($k_{\text{eff}}^{-1} = k_1^{-1} + k_2^{-1}$).
2. **Simple Pendulum Small-Angle Period:** Simulate a simple pendulum of length $L = 1.0\text{ m}$ at $\theta_0 = 5^\circ$ and verify $T \approx 2\pi\sqrt{L/g}$.
3. **Phase Quadrature Plot:** Plot $x(t)/x_{\max}$, $v(t)/v_{\max}$, and $a(t)/a_{\max}$ on the same axes to verify $\pi/2$ and $\pi$ phase shifts visually.
