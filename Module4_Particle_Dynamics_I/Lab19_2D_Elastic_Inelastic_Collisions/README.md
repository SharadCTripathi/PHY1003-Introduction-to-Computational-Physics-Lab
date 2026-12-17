# Lab 19: 2D Oblique Collisions and Center-of-Mass Frame

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab19_2D_Elastic_Inelastic_Collisions.lab19_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab19_2D_Elastic_Inelastic_Collisions/lab19_simulation.ipynb`

## 1. Physics and Mathematical Background

In a two-dimensional collision, linear momentum is conserved along both perpendicular axes:
$$m_1 \vec{u}_1 + m_2 \vec{u}_2 = m_1 \vec{v}_1 + m_2 \vec{v}_2$$
When $m_2$ is initially at rest and the collision is elastic with equal masses ($m_1 = m_2$), the two outgoing velocity vectors always separate by $90^\circ$ ($\theta_1 + \theta_2 = 90^\circ$).

## 2. Worked Demonstration and Reference Plot

The worked example plots the initial and final momentum vectors for an oblique 2D collision ($m_1 = 4.0\text{ kg}$ emerging at $+32^\circ$, $m_2 = 6.1\text{ kg}$ emerging at $-41^\circ$), verifying vector closure $\vec{p}_i = \vec{p}_{1f} + \vec{p}_{2f}$.

![Lab 19 Reference Plot](../../assets/figures/lab19_example.png)

## 3. Coding Tasks in `lab19_solver.py`

1. `reconstruct_initial_velocity_2d(m1, v1, theta1_deg, m2, v2, theta2_deg)`: Reconstruct pre-collision `(speed, angle_deg)` of $m_1$.
2. `verify_2d_momentum_and_energy(m1, u1_vec, m2, u2_vec, v1_vec, v2_vec)`: Return momentum discrepancy and kinetic energy loss.
3. `elastic_2d_disk_collision(m1, m2, v1_vec, v2_vec, normal_vec)`: Compute 2D normal/tangential elastic disk scattering.

## 4. Additional Practice Problems

1. **90-Degree Scattering:** Verify numerically using `elastic_2d_disk_collision` that two equal-mass disks always exit at $\vec{v}_1 \cdot \vec{v}_2 = 0$ when one is initially stationary.
2. **Center-of-Mass Frame:** Transform initial and final velocities into the center-of-mass frame ($\vec{v}_{\text{cm}} = \frac{m_1\vec{u}_1 + m_2\vec{u}_2}{m_1 + m_2}$) and verify total momentum is zero.
3. **Glancing Impact Sweep:** Vary the impact normal angle from $0^\circ$ to $80^\circ$ and plot the scattering angle of the projectile.
