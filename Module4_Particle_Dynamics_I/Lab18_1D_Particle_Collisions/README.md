# Lab 18: 1D Particle Collisions and Restitution

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab18_1D_Particle_Collisions.lab18_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab18_1D_Particle_Collisions/lab18_simulation.ipynb`

Collisions let us test two fundamental conservation principles side by side: linear momentum is conserved in *every* isolated collision, while kinetic energy is conserved *only* when the collision is elastic ($e = 1$).

## 1. Governing Relations

$$m_1 u_1 + m_2 u_2 = m_1 v_1 + m_2 v_2, \qquad v_2 - v_1 = e (u_1 - u_2)$$
- $e = 1$: Perfectly elastic ($\Delta K = 0$).
- $e = 0$: Perfectly inelastic (blocks stick together; kinetic energy loss $\Delta K = \frac{1}{2}\mu(u_1 - u_2)^2$ where $\mu = \frac{m_1 m_2}{m_1 + m_2}$).

## 2. Worked Example and Reference Plot

Run `lab18_solver.py` to see how the final speeds of two unequal blocks ($1\text{ kg}$ and $2\text{ kg}$) and the energy lost to heat vary smoothly as $e$ goes from $0$ to $1$:

![Lab 18 Reference Plot](../../assets/figures/lab18_example.png)

## 3. Your Coding Tasks in `lab18_solver.py`

1. `collide_1d(m1, m2, u1, u2, e)`: Compute `(v1, v2, delta_ke)`.
2. `infer_restitution_from_stop(m1, m2)`: Find $e$ when $m_1$ hits stationary $m_2$ and $m_1$ stops dead after impact.
3. `simulate_two_blocks_1d(m1, m2, x1_0, x2_0, u1, u2, e, dt, t_max)`: Time-step two moving blocks and trigger impact when they meet.

## 4. Extra Practice Problems

1. **Heavy vs. Light Limit:** Test $m_1 = 100\text{ kg}$ striking $m_2 = 1\text{ kg}$ elastically at $u_1 = 5\text{ m/s}$, and check that $v_2 \approx 2 u_1$.
2. **Equal-Mass Swap:** Confirm numerically that identical masses exchange velocities when $e = 1$.
3. **Ballistic Block:** A $20\text{ g}$ bullet at $300\text{ m/s}$ embeds ($e = 0$) in a $2\text{ kg}$ block. Calculate the post-impact velocity and fraction of kinetic energy lost.
