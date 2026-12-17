# Lab 22: Energy and Phase Portrait of Simple Harmonic Motion

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab22_Energy_Phase_SHM.lab22_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab22_Energy_Phase_SHM/lab22_simulation.ipynb`

## 1. Physics and Mathematical Background

For an undamped harmonic oscillator of mass $m$, spring constant $k$, and amplitude $A$:
$$U(x) = \frac{1}{2}k x^2, \qquad K(x) = \frac{1}{2}k (A^2 - x^2), \qquad E = K + U = \frac{1}{2}k A^2$$
In the $(x, v)$ phase plane, the trajectory traces a closed ellipse $\frac{x^2}{A^2} + \frac{v^2}{(A\omega)^2} = 1$.

## 2. Worked Demonstration and Reference Plot

The worked example plots kinetic energy $K(x)$, potential energy $U(x)$, and total energy $E$ across $[-A, A]$ alongside the phase-space ellipse $(x, v)$.

![Lab 22 Reference Plot](../../assets/figures/lab22_example.png)

## 3. Coding Tasks in `lab22_solver.py`

1. `shm_energy_profiles(mass, k, amplitude, n_pts)`: Compute $K(x), U(x), E_{\text{tot}}(x)$.
2. `vibrating_platform_max_amplitude(freq_hz, g)`: Find the critical vertical oscillation amplitude where a resting mass loses contact ($a_{\max} = g$).
3. `inelastic_block_spring_amplitude(m_moving, v_in, m_spring, k)`: Compute the oscillation amplitude after an inelastic collision into a spring-attached block.

## 4. Additional Practice Problems

1. **Equal-Energy Point:** Verify from your energy curve that $K = U = \frac{1}{2}E$ occurs at $x = \pm A / \sqrt{2}$, and $K/E = 3/4$ at $x = A/2$.
2. **CGS Potential Field:** A $100\text{ g}$ particle moves in potential $U(x) = 5x^2 + 10\text{ ergs}$ (verify units and compute frequency $\nu$).
3. **Phase Portrait Scaling:** Overlay phase ellipses for three different amplitudes $A \in \{0.05, 0.10, 0.15\}\text{ m}$.
