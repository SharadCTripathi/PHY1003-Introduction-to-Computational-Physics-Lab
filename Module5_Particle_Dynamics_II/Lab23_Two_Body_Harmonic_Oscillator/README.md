# Lab 23: Two-Body Coupled Harmonic Oscillator

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab23_Two_Body_Harmonic_Oscillator.lab23_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab23_Two_Body_Harmonic_Oscillator/lab23_simulation.ipynb`

When two oscillators are linked by a coupling spring, pushing one sets the other into motion—and energy sloshes back and forth between them. Today we integrate a coupled two-mass system with RK4 and uncover its **normal modes** using the Fast Fourier Transform (FFT).

## 1. Coupled Equations and Normal Modes

Two equal masses $m$ joined by three equal springs $k$ between fixed walls obey:
$$m \ddot{x}_1 = -k x_1 + k(x_2 - x_1), \qquad m \ddot{x}_2 = -k x_2 + k(x_1 - x_2)$$
- **In-phase mode ($x_1 = x_2$):** $\omega_1 = \sqrt{k / m}$ (the middle spring never stretches).
- **Out-of-phase mode ($x_1 = -x_2$):** $\omega_2 = \sqrt{3k / m}$ (the middle spring stretches twice as much).

## 2. Worked Example and Reference Plot

Run `lab23_solver.py` to pull Mass 1 aside while holding Mass 2 at equilibrium ($x_1(0) = 1, x_2(0) = 0$) and watch periodic energy beats alongside the two sharp FFT frequency peaks:

![Lab 23 Reference Plot](../../assets/figures/lab23_example.png)

## 3. Your Coding Tasks in `lab23_solver.py`

1. `coupled_normal_frequencies(m, k)`: Return $(\omega_1, \omega_2)$.
2. `simulate_coupled_oscillator(m, k, x1_0, x2_0, dt, t_max)`: Integrate $[x_1, v_1, x_2, v_2]$ via RK4.

## 4. Extra Practice Problems

1. **Isolate Each Normal Mode:** Run your solver with $(x_1, x_2) = (1, 1)$ and then $(1, -1)$ to confirm each oscillates at a single pure frequency.
2. **Weak-Coupling Beats:** Reduce the middle spring to $k_{\text{mid}} = 0.1 k$ and watch slow, dramatic beats transfer all energy back and forth.
3. **Unequal Masses:** Set $m_1 = 1\text{ kg}$ and $m_2 = 2\text{ kg}$ and inspect the shifted FFT peaks.
