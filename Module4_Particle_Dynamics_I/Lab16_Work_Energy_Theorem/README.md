# Lab 16: Work-Energy Theorem and Kinetic Friction

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab16_Work_Energy_Theorem.lab16_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab16_Work_Energy_Theorem/lab16_simulation.ipynb`

## 1. Physics and Mathematical Background

The work-energy theorem relates the net mechanical work done on a particle to its change in kinetic energy:
$$W_{\text{net}} = \int_C \vec{F}_{\text{net}} \cdot d\vec{r} = \Delta K = \frac{1}{2}m v_f^2 - \frac{1}{2}m v_i^2$$
- **Conservative forces** ($\nabla \times \vec{F} = \vec{0}$): Closed-loop work $\oint \vec{F}\cdot d\vec{r} = 0$, and $K + U$ remains constant.
- **Non-conservative forces** (such as kinetic friction $f_k = \mu_k N$): Dissipate mechanical energy along the path.

## 2. Worked Demonstration and Reference Plot

The worked example plots kinetic energy, gravitational potential energy, and constant total mechanical energy during free fall of a $2\text{ kg}$ body from $h_0 = 20\text{ m}$.

![Lab 16 Reference Plot](../../assets/figures/lab16_example.png)

## 3. Coding Tasks in `lab16_solver.py`

1. `net_work_rough_surface(mass, force_vec, disp_vec, mu_k)`: Compute net work done on a block pushed along a rough floor.
2. `free_fall_energy_profile(mass, h0, n_pts)`: Verify conservation of $K + U$ across height $h \in [0, h_0]$.
3. `line_integral_work(force_fn, path_pts)`: Numerically integrate $\int \vec{F}\cdot d\vec{r}$ along a closed path to distinguish conservative from non-conservative force fields.

## 4. Additional Practice Problems

1. **Diver Energy Check:** A diver drops from a $10.0\text{ m}$ board. Compute their speed at $5.0\text{ m}$ above the water and at impact ($0\text{ m}$).
2. **CGS Work Calculation:** Compute the work done in ergs (CGS) when a $50\text{ N}$ force displaces a $2\text{ kg}$ mass by $10\text{ m}$.
3. **Path Independence Test:** Integrate $\vec{F}(x, y) = (2xy, x^2)$ from $(0, 0)$ to $(1, 1)$ along a straight line and along the parabola $y = x^2$, and confirm identical work.
