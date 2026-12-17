# Lab 18: 1D Particle Collisions and Coefficient of Restitution

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab18_1D_Particle_Collisions.lab18_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab18_1D_Particle_Collisions/lab18_simulation.ipynb`

## 1. Physics and Mathematical Background

In any 1D collision between masses $m_1, m_2$ with initial velocities $u_1, u_2$, total linear momentum is conserved:
$$m_1 u_1 + m_2 u_2 = m_1 v_1 + m_2 v_2$$
The relative separation speed is governed by the coefficient of restitution $e \in [0, 1]$:
$$v_2 - v_1 = e (u_1 - u_2)$$
- $e = 1$: Perfectly elastic collision ($\Delta K = 0$).
- $e = 0$: Perfectly inelastic collision (maximum kinetic energy loss $\Delta K = \frac{1}{2}\mu (u_1 - u_2)^2$, where $\mu = \frac{m_1 m_2}{m_1 + m_2}$).

## 2. Worked Demonstration and Reference Plot

The worked example computes and plots post-collision velocities $(v_1, v_2)$ and kinetic energy loss $\Delta K$ across $e \in [0, 1]$ for unequal masses ($m_1 = 1\text{ kg}$, $m_2 = 2\text{ kg}$).

![Lab 18 Reference Plot](../../assets/figures/lab18_example.png)

## 3. Coding Tasks in `lab18_solver.py`

1. `collide_1d(m1, m2, u1, u2, e)`: Compute `(v1, v2, delta_ke)`.
2. `infer_restitution_from_stop(m1, m2)`: Find $e$ when $m_1$ hits stationary $m_2$ and $m_1$ stops after impact.
3. `simulate_two_blocks_1d(m1, m2, x1_0, x2_0, u1, u2, e, dt, t_max)`: Time-step two colliding blocks with impact detection.

## 4. Additional Practice Problems

1. **Heavy-on-Light Limit:** Compute $(v_1, v_2)$ when $m_1 = 100\text{ kg}$ hits $m_2 = 1\text{ kg}$ elastically at $u_1 = 5\text{ m/s}, u_2 = 0$, and verify $v_2 \approx 2u_1$.
2. **Symmetric Collision:** Verify that equal masses exchange velocities cleanly when $e = 1$.
3. **Ballistic Pendulum:** A $20\text{ g}$ bullet at $300\text{ m/s}$ embeds ($e = 0$) into a $2\text{ kg}$ block. Compute post-impact velocity and kinetic energy dissipated as heat.
