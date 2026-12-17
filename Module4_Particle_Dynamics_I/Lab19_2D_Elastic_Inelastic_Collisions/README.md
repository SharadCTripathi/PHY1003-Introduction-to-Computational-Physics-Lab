# Lab 19: 2D Oblique Collisions and Center-of-Mass Frame

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab19_2D_Elastic_Inelastic_Collisions.lab19_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab19_2D_Elastic_Inelastic_Collisions/lab19_simulation.ipynb`

Real collisions—from billiard balls to particle scattering—happen in two dimensions rather than along a single line. Here we enforce momentum conservation in vector form and model glancing elastic disk collisions.

## 1. Vector Momentum Conservation

$$m_1 \vec{u}_1 + m_2 \vec{u}_2 = m_1 \vec{v}_1 + m_2 \vec{v}_2$$
A nice geometric check: when two equal masses collide elastically and one starts at rest, their outgoing velocity vectors always form a $90^\circ$ angle ($\vec{v}_1 \cdot \vec{v}_2 = 0$).

## 2. Worked Example and Reference Plot

Run `lab19_solver.py` to reconstruct an incoming particle's momentum vector from two scattered fragments emerging at $+32^\circ$ and $-41^\circ$, and view the closed vector triangle:

![Lab 19 Reference Plot](../../assets/figures/lab19_example.png)

## 3. Your Coding Tasks in `lab19_solver.py`

1. `reconstruct_initial_velocity_2d(m1, v1, theta1_deg, m2, v2, theta2_deg)`: Reconstruct pre-collision `(speed, angle_deg)` of $m_1$.
2. `verify_2d_momentum_and_energy(m1, u1_vec, m2, u2_vec, v1_vec, v2_vec)`: Return momentum error and kinetic energy loss.
3. `elastic_2d_disk_collision(m1, m2, v1_vec, v2_vec, normal_vec)`: Update 2D velocities along the collision normal while keeping tangential components unchanged.

## 4. Extra Practice Problems

1. **Right-Angle Scattering:** Verify numerically with `elastic_2d_disk_collision` that equal-mass disks emerge perpendicular to each other whenever the target begins at rest.
2. **Center-of-Mass Frame:** Subtract $\vec{v}_{\text{cm}} = \frac{m_1\vec{u}_1 + m_2\vec{u}_2}{m_1 + m_2}$ from all velocities and verify total momentum equals zero before and after impact.
3. **Glancing Angle Sweep:** Vary the collision normal angle from $0^\circ$ to $80^\circ$ and plot the outgoing scattering angle.
