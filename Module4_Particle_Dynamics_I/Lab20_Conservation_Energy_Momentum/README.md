# Lab 20: Conservation of Energy and Angular Momentum

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab20_Conservation_Energy_Momentum.lab20_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab20_Conservation_Energy_Momentum/lab20_simulation.ipynb`

In our final Module 4 lab, we combine energy conversion with elastic collisions, and then step into 2D orbital dynamics where conservation of angular momentum keeps our simulation honest over thousands of time steps.

## 1. Key Physics

- **Pendulum-Block Impact:** A pendulum bob $m_1$ released from horizontal length $L$ enters the bottom of its swing at speed $u_1 = \sqrt{2gL}$ before striking $m_2$.
- **Central Forces:** Any force directed radially, $\vec{F} = f(r)\hat{r}$, produces zero torque ($\vec{r}\times\vec{F} = \vec{0}$), so angular momentum $L_z = m(x v_y - y v_x)$ and total energy $E = K + U(r)$ remain strictly constant. For $\vec{F} = -k r^3 \hat{r}$, the potential is $U(r) = \frac{1}{4}k r^4$.

## 2. Worked Example and Reference Plot

Run `lab20_solver.py` to integrate a 2D orbit under $\vec{F} = -k r^3 \hat{r}$ using Velocity Verlet—notice the beautiful precessing rosette orbit alongside rock-steady $L_z$ and $E$:

![Lab 20 Reference Plot](../../assets/figures/lab20_example.png)

## 3. Your Coding Tasks in `lab20_solver.py`

1. `pendulum_block_collision(m1, m2, length_m, g)`: Compute post-collision speeds for the swinging ball and stationary block.
2. `central_force_orbit(k, mass, r0_vec, v0_vec, dt, n_steps)`: Implement Velocity Verlet for $\vec{F} = -k r^3 \hat{r}$ and verify $L_z$ and $E$ conservation.

## 4. Extra Practice Problems

1. **Kepler Gravity Orbit:** Change the force law to $\vec{F} = -\frac{GMm}{r^2}\hat{r}$ and see how inverse-square gravity produces closed ellipses with no precession.
2. **Rebound Swing Height:** From `pendulum_block_collision`, find how high the ball $m_1$ swings back up after rebounding.
3. **Why Symplectic Matters:** Run the same central-force orbit with Forward Euler at the same $\Delta t$ and observe how quickly $L_z$ and $E$ drift.
