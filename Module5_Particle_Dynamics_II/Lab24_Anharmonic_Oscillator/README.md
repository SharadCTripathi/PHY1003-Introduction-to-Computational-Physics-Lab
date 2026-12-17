# Lab 24: Anharmonic Oscillators and the Nonlinear Pendulum

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab24_Anharmonic_Oscillator.lab24_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab24_Anharmonic_Oscillator/lab24_simulation.ipynb`

Real springs stiffen or soften at large stretch, and a real pendulum's period slows down when swung high. In this lab, we drop the small-angle approximation and see how nonlinearity changes both wave shapes and periods.

## 1. Nonlinear Models

- **Large-Angle Pendulum:** $\ddot{\theta} = -\frac{g}{L}\sin\theta$. Unlike a linear spring, period $T(\theta_0)$ grows with starting angle $\theta_0$.
- **Duffing Oscillator:** $U(x) = \frac{1}{2}kx^2 + \frac{1}{4}\beta x^4$, giving $m\ddot{x} = -kx - \beta x^3$.

## 2. Worked Example and Reference Plot

Run `lab24_solver.py` to compare harmonic vs. Duffing potentials and see a $140^\circ$ pendulum lag noticeably behind the small-angle cosine curve:

![Lab 24 Reference Plot](../../assets/figures/lab24_example.png)

## 3. Your Coding Tasks in `lab24_solver.py`

1. `simulate_nonlinear_pendulum(length, theta0_deg, dt, t_max, g)`: Integrate $\ddot{\theta} = -(g/L)\sin\theta$.
2. `simulate_duffing_anharmonic(k, beta, mass, x0, dt, t_max)`: Integrate the Duffing potential using Velocity Verlet and check energy conservation.

## 4. Extra Practice Problems

1. **Period vs. Amplitude:** Measure the pendulum's period at $\theta_0 \in \{5^\circ, 30^\circ, 60^\circ, 90^\circ, 120^\circ\}$ and plot $T(\theta_0) / T_0$.
2. **Double-Well Potential:** Set $k = -10$ and $\beta = +10$ in the Duffing solver and plot trajectories trapped in one well vs. crossing over the barrier.
3. **Hardening vs. Softening:** Compare $\beta = +40$ against $\beta = -5$ starting from $x_0 = 0.5\text{ m}$.
