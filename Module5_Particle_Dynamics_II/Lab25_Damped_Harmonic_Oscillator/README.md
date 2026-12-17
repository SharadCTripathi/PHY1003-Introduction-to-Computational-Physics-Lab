# Lab 25: Damped Harmonic Oscillator

**Module:** 5 (CO1, CO2, CO3, CO4) — *Syllabus Hands-On Session 5*  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab25_Damped_Harmonic_Oscillator.lab25_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab25_Damped_Harmonic_Oscillator/lab25_simulation.ipynb`

## 1. Physics and Mathematical Background

A damped harmonic oscillator experiences both a Hookean restoring force and a linear viscous damping force:
$$m \ddot{x} + b \dot{x} + k x = 0 \quad \Longleftrightarrow \quad \ddot{x} + 2\gamma \dot{x} + \omega_0^2 x = 0$$
where $\gamma = \frac{b}{2m}$ and $\omega_0 = \sqrt{\frac{k}{m}}$:
- **Underdamped ($\gamma < \omega_0$):** Oscillates with decaying envelope $e^{-\gamma t}$ and angular frequency $\omega_d = \sqrt{\omega_0^2 - \gamma^2}$.
- **Critically damped ($\gamma = \omega_0$):** Returns to equilibrium fastest without oscillating.
- **Overdamped ($\gamma > \omega_0$):** Decays exponentially without oscillation.

## 2. Worked Demonstration and Reference Plot

The worked example simulates all three damping regimes from the same initial displacement ($x_0 = 1.0\text{ m}$), showing both displacement decay $x(t)$ and inward phase-space spirals $(x, v)$.

![Lab 25 Reference Plot](../../assets/figures/lab25_example.png)

## 3. Coding Tasks in `lab25_solver.py`

1. `classify_damping_regime(mass, k, b)`: Classify the regime and compute the damped period when underdamped.
2. `simulate_damped_oscillator(mass, k, b, x0, v0, dt, t_max)`: Integrate the damped equation via RK4.

## 4. Additional Practice Problems

1. **System Classification:** For $m = 2\text{ kg}$, $k = 50\text{ N/m}$, and $b = 0.5\text{ Ns/m}$, find the regime, damped period $T_d$, and time required for amplitude to drop to $1/e$ of its initial value.
2. **Quality Factor $Q$:** Compute the quality factor $Q = \omega_0 / (2\gamma)$ and verify exponential energy decay $E(t) \approx E_0 e^{-2\gamma t}$.
3. **Shock Absorber Design:** Find the exact damping constant $b_{\text{crit}}$ for a $300\text{ kg}$ vehicle quarter-suspension with $k = 12000\text{ N/m}$.
