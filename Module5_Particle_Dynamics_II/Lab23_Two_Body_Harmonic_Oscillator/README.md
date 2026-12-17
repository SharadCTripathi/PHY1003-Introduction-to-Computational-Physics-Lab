# Lab 23: Two-Body Coupled Harmonic Oscillator and Normal Modes

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab23_Two_Body_Harmonic_Oscillator.lab23_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab23_Two_Body_Harmonic_Oscillator/lab23_simulation.ipynb`

## 1. Physics and Mathematical Background

Two equal masses $m$ coupled between fixed walls by three springs of stiffness $k$ satisfy:
$$m \ddot{x}_1 = -k x_1 + k(x_2 - x_1), \qquad m \ddot{x}_2 = -k x_2 + k(x_1 - x_2)$$
The system possesses two normal modes:
- **In-phase (symmetric, $x_1 = x_2$):** $\omega_1 = \sqrt{k / m}$.
- **Out-of-phase (antisymmetric, $x_1 = -x_2$):** $\omega_2 = \sqrt{3k / m}$.

## 2. Worked Demonstration and Reference Plot

The worked example plots both coupled displacements $x_1(t), x_2(t)$ when only mass 1 is displaced initially ($x_1(0) = 1, x_2(0) = 0$), demonstrating energy beats and normal-mode FFT peaks.

![Lab 23 Reference Plot](../../assets/figures/lab23_example.png)

## 3. Coding Tasks in `lab23_solver.py`

1. `coupled_normal_frequencies(m, k)`: Return $(\omega_1, \omega_2)$.
2. `simulate_coupled_oscillator(m, k, x1_0, x2_0, dt, t_max)`: Integrate the coupled 4D state $[x_1, v_1, x_2, v_2]$ via RK4.

## 4. Additional Practice Problems

1. **Pure Normal Modes:** Verify that initial condition $(x_1, x_2) = (1, 1)$ oscillates purely at $\omega_1$, while $(1, -1)$ oscillates purely at $\omega_2$.
2. **Weak Coupling Beats:** Set the middle spring constant $k_{\text{mid}} = 0.1 k$ and observe slow periodic energy transfer between the two masses.
3. **Asymmetric Masses:** Repeat the FFT spectrum with $m_1 = 1\text{ kg}$ and $m_2 = 2\text{ kg}$ and compare with the $2\times 2$ stiffness matrix eigenvalues.
