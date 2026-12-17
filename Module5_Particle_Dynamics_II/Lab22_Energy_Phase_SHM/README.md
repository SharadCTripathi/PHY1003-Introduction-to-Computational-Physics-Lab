# Lab 22: Energy and Phase Space of Harmonic Oscillators

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab22_Energy_Phase_SHM.lab22_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab22_Energy_Phase_SHM/lab22_simulation.ipynb`

Instead of watching displacement $x(t)$ alone, physicists often plot velocity $v$ against position $x$—the **phase portrait**. In this lab, we pair energy conservation curves with phase-space ellipses and apply them to classic mechanics puzzles.

## 1. Energy and Phase Ellipse

$$U(x) = \frac{1}{2}k x^2, \qquad K(x) = \frac{1}{2}k (A^2 - x^2), \qquad E = \frac{1}{2}k A^2$$
In the $(x, v)$ plane, constant total energy traces a closed ellipse: $\frac{x^2}{A^2} + \frac{v^2}{(A\omega)^2} = 1$.

## 2. Worked Example and Reference Plot

Run `lab22_solver.py` to view kinetic and potential energies trading smoothly across $[-A, +A]$ alongside the matching $(x, v)$ phase ellipse:

![Lab 22 Reference Plot](../../assets/figures/lab22_example.png)

## 3. Your Coding Tasks in `lab22_solver.py`

1. `shm_energy_profiles(mass, k, amplitude, n_pts)`: Return `(x, KE, PE, E_total)`.
2. `vibrating_platform_max_amplitude(freq_hz, g)`: Find the critical vertical amplitude where a block resting on a vibrating platform loses contact ($a_{\max} = g$).
3. `inelastic_block_spring_amplitude(m_moving, v_in, m_spring, k)`: Find the spring compression amplitude after a moving block collides inelastically with a spring-attached block.

## 4. Extra Practice Problems

1. **Equal-Energy Points:** Verify numerically where $K = U$ ($x = \pm A/\sqrt{2}$) and check that $K/E = 3/4$ when $x = A/2$.
2. **CGS Potential Well:** Find the frequency of a $100\text{ g}$ particle moving in $U(x) = 5x^2 + 10\text{ ergs}$ (pay close attention to units!).
3. **Nested Phase Ellipses:** Plot phase ellipses for $A = 0.05, 0.10, 0.15\text{ m}$ on one figure and check why phase trajectories never cross.
