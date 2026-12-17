# Lab 24: Anharmonic Oscillator and Nonlinear Pendulum

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab24_Anharmonic_Oscillator.lab24_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab24_Anharmonic_Oscillator/lab24_simulation.ipynb`

## 1. Physics and Mathematical Background

Real physical oscillators deviate from Hooke's law at large amplitudes:
- **Nonlinear Simple Pendulum:** $\ddot{\theta} = -\frac{g}{L}\sin\theta$. Unlike the small-angle approximation ($\sin\theta \approx \theta$), the period $T(\theta_0)$ increases with initial angle $\theta_0$.
- **Duffing Anharmonic Oscillator:** $U(x) = \frac{1}{2}kx^2 + \frac{1}{4}\beta x^4$, yielding $m\ddot{x} = -kx - \beta x^3$. When $\beta > 0$ (hardening spring), larger amplitudes oscillate faster.

## 2. Worked Demonstration and Reference Plot

The worked example compares the harmonic potential well against the Duffing anharmonic potential and shows how a large-angle pendulum ($\theta_0 = 140^\circ$) departs from a simple sinusoid.

![Lab 24 Reference Plot](../../assets/figures/lab24_example.png)

## 3. Coding Tasks in `lab24_solver.py`

1. `simulate_nonlinear_pendulum(length, theta0_deg, dt, t_max, g)`: Integrate $\ddot{\theta} = -(g/L)\sin\theta$ via Velocity Verlet / Euler-Cromer.
2. `simulate_duffing_anharmonic(k, beta, mass, x0, dt, t_max)`: Integrate the Duffing potential and verify energy conservation.

## 4. Additional Practice Problems

1. **Period vs. Amplitude:** Measure the oscillation period of the nonlinear pendulum at $\theta_0 \in \{5^\circ, 30^\circ, 60^\circ, 90^\circ, 120^\circ\}$ and compare with $T_0 = 2\pi\sqrt{L/g}$.
2. **Double-Well Potential:** Set $k = -10\text{ N/m}$ and $\beta = +10\text{ N/m}^3$ in the Duffing solver and plot phase portraits starting near each equilibrium well.
3. **Hardening vs. Softening Spring:** Compare trajectories for $\beta = +40$ vs. $\beta = -5$ from $x_0 = 0.5\text{ m}$.
