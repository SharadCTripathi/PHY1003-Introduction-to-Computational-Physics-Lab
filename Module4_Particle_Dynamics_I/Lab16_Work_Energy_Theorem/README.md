# Lab 16: Work-Energy Theorem and Kinetic Friction

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab16_Work_Energy_Theorem.lab16_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab16_Work_Energy_Theorem/lab16_simulation.ipynb`

Energy conservation is one of the strongest sanity checks you can put in any physics simulation. Today we compute mechanical work along 2D paths, account for kinetic friction, and verify how kinetic and potential energies trade off during free fall.

## 1. Key Physics

$$W_{\text{net}} = \int_C \vec{F}_{\text{net}} \cdot d\vec{r} = \Delta K = \frac{1}{2}m v_f^2 - \frac{1}{2}m v_i^2$$
- Conservative forces ($\nabla\times\vec{F} = \vec{0}$) do zero net work around any closed loop ($\oint \vec{F}\cdot d\vec{r} = 0$).
- Non-conservative forces like kinetic friction ($f_k = \mu_k N$) remove mechanical energy along the path.

## 2. Worked Example and Reference Plot

Run `lab16_solver.py` to see kinetic energy, potential energy, and total mechanical energy plotted against height for a $2\text{ kg}$ body falling from $20\text{ m}$:

![Lab 16 Reference Plot](../../assets/figures/lab16_example.png)

## 3. Your Coding Tasks in `lab16_solver.py`

1. `net_work_rough_surface(mass, force_vec, disp_vec, mu_k)`: Compute net work done when pushing a block with an angled force on a rough floor.
2. `free_fall_energy_profile(mass, h0, n_pts)`: Verify that $K + U$ stays constant from $h_0$ to the ground.
3. `line_integral_work(force_fn, path_pts)`: Integrate $\vec{F}\cdot d\vec{r}$ numerically along a closed loop to separate conservative from non-conservative fields.

## 4. Extra Practice Problems

1. **Diver Speed:** A diver drops from a $10.0\text{ m}$ board. Find their speed at $5.0\text{ m}$ above the water and right as they hit the water.
2. **Work in CGS Units:** Write a helper converting work done by a $50\text{ N}$ force over $10\text{ m}$ from Joules into ergs.
3. **Path Independence:** Integrate $\vec{F}(x, y) = (2xy, x^2)$ from $(0, 0)$ to $(1, 1)$ along $y = x$ and along $y = x^2$, and confirm both give the exact same work.
