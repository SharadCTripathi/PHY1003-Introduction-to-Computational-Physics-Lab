# Lab 25: Damped Harmonic Oscillators

**Module:** 5 (CO1, CO2, CO3, CO4) - *Syllabus Hands-On Session 5*  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab25_Damped_Harmonic_Oscillator.lab25_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab25_Damped_Harmonic_Oscillator/lab25_simulation.ipynb`

Real mechanical systems lose energy to friction or fluid resistance. Adding a linear velocity-damping term $-b\dot{x}$ splits oscillatory behavior into three distinct physical regimes.

## 1. The Three Damping Regimes

$$m \ddot{x} + b \dot{x} + k x = 0 \quad \Longleftrightarrow \quad \ddot{x} + 2\gamma \dot{x} + \omega_0^2 x = 0$$
with $\gamma = \frac{b}{2m}$ and $\omega_0 = \sqrt{\frac{k}{m}}$:
- **Underdamped ($\gamma < \omega_0$):** Oscillates with decaying envelope $e^{-\gamma t}$ and frequency $\omega_d = \sqrt{\omega_0^2 - \gamma^2}$.
- **Critically damped ($\gamma = \omega_0$):** Returns to rest as quickly as possible without overshooting.
- **Overdamped ($\gamma > \omega_0$):** Creeps slowly back to zero with no oscillation.

## 2. Worked Example and Reference Plot

Run `lab25_solver.py` to compare all three regimes starting from $x_0 = 1.0\text{ m}$, and notice how the underdamped trajectory spirals inward toward the origin in phase space:

![Lab 25 Reference Plot](../../assets/figures/lab25_example.png)

## 3. Your Coding Tasks in `lab25_solver.py`

1. `classify_damping_regime(mass, k, b)`: Return the regime name and damped period (or `None` if non-oscillatory).
2. `simulate_damped_oscillator(mass, k, b, x0, v0, dt, t_max)`: Integrate damped motion using RK4.

## 4. Extra Practice Problems

1. **System Analysis:** For $m = 2\text{ kg}$, $k = 50\text{ N/m}$, and $b = 0.5\text{ Ns/m}$, determine the regime, damped period $T_d$, and $1/e$ amplitude decay time.
2. **Quality Factor $Q$:** Compute $Q = \omega_0 / (2\gamma)$ and verify on a semilog plot that mechanical energy decays as $E_0 e^{-2\gamma t}$.
3. **Suspension Tuning:** Calculate the critical damping constant $b_{\text{crit}}$ for a $300\text{ kg}$ car wheel assembly with $k = 12000\text{ N/m}$.
