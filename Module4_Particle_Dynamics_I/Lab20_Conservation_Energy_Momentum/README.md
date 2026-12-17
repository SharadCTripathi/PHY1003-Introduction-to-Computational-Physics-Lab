# Lab 20: Conservation of Energy and Angular Momentum

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab20_Conservation_Energy_Momentum.lab20_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab20_Conservation_Energy_Momentum/lab20_simulation.ipynb`

## 1. Physics and Mathematical Background

- **Coupled Mechanical Events:** A pendulum bob of mass $m_1$ released from horizontal length $L$ converts potential energy $m_1 g L$ into kinetic energy $\frac{1}{2}m_1 u_1^2$ before undergoing an elastic collision with a resting block $m_2$.
- **Central Forces and Angular Momentum:** Any central force $\vec{F}(\vec{r}) = f(r)\hat{r}$ exerts zero torque ($\vec{\tau} = \vec{r}\times\vec{F} = \vec{0}$), conserving angular momentum $\vec{L} = \vec{r}\times\vec{p}$ and total energy $E = K + U(r)$. For $\vec{F} = -k r^3 \hat{r}$, the potential is $U(r) = \frac{1}{4}k r^4$.

## 2. Worked Demonstration and Reference Plot

The worked example integrates a 2D central-force orbit under $\vec{F} = -k r^3 \hat{r}$ with Velocity Verlet, showing the precessing rosette orbit alongside constant $L_z$ and $E$.

![Lab 20 Reference Plot](../../assets/figures/lab20_example.png)

## 3. Coding Tasks in `lab20_solver.py`

1. `pendulum_block_collision(m1, m2, length_m, g)`: Compute post-collision speeds for the pendulum-block system.
2. `central_force_orbit(k, mass, r0_vec, v0_vec, dt, n_steps)`: Implement Velocity Verlet for $\vec{F} = -k r^3 \hat{r}$ and verify conservation of $L_z$ and $E$.

## 4. Additional Practice Problems

1. **Kepler Inverse-Square Orbit:** Replace the force law with $\vec{F} = -\frac{GMm}{r^2}\hat{r}$ and verify closed elliptical orbits (no precession!) and Kepler's equal-areas law.
2. **Rebound Swing Height:** Using `pendulum_block_collision`, calculate the maximum height reached by the ball $m_1$ on its rebound swing.
3. **Angular Momentum Drift:** Compare forward Euler vs. Velocity Verlet over 10 orbital periods to see why symplectic integrators are required for orbital simulations.
