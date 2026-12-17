# Lab 21: Simple Harmonic Motion and Numerical Stability

**Module:** 5 (CO1, CO2, CO3, CO4) - *Syllabus Hands-On Session 4*  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab21_Simple_Harmonic_Motion.lab21_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab21_Simple_Harmonic_Motion/lab21_simulation.ipynb`

Simple harmonic motion is the cornerstone of wave and vibration physics. Here we verify the exact phase relationships between position, velocity, and acceleration—and discover why choosing the right numerical integrator makes or breaks long-time oscillation simulations.

## 1. Equations of Simple Harmonic Motion

With $\omega = \sqrt{k / m}$ and period $T = 2\pi/\omega$:
$$x(t) = A\cos(\omega t + \phi), \qquad v(t) = -A\omega\sin(\omega t + \phi), \qquad a(t) = -\omega^2 x(t)$$
Notice that Forward Euler uses the old velocity to update position, which slowly injects fake energy into the oscillator. Simply updating velocity *first* and using the new velocity to update position (**Euler-Cromer**) fixes this drift!

## 2. Worked Example and Reference Plot

Run `lab21_solver.py` to watch Forward Euler's amplitude and energy climb artificially while Symplectic Euler-Cromer stays locked around $E / E_0 = 1$:

![Lab 21 Reference Plot](../../assets/figures/lab21_example.png)

## 3. Your Coding Tasks in `lab21_solver.py`

1. `shm_analytic(mass, k, x0, v0, t)`: Compute exact `(x, v, a)` arrays.
2. `parallel_springs_summary(mass, k1, k2, x0, t_eval)`: Find $\omega$, period $T$, and displacement for parallel springs.
3. `shm_euler_and_cromer(omega, x0, v0, dt, t_max, method)`: Implement both integrators and compare their energy drift.

## 4. Extra Practice Problems

1. **Series vs. Parallel Springs:** Compare the period of $m = 2\text{ kg}$ on $k_1 = 100\text{ N/m}$ and $k_2 = 200\text{ N/m}$ connected in parallel vs. in series.
2. **Simple Pendulum:** Simulate a $1.0\text{ m}$ simple pendulum released from $\theta_0 = 5^\circ$ and verify $T \approx 2\pi\sqrt{L/g}$.
3. **Phase Shifts on One Plot:** Plot normalized $x(t)/x_{\max}$, $v(t)/v_{\max}$, and $a(t)/a_{\max}$ together to see the $\pi/2$ and $\pi$ phase differences directly.
