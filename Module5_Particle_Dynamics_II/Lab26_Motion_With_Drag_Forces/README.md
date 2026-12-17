# Lab 26: Motion with Linear and Quadratic Drag Forces

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab26_Motion_With_Drag_Forces.lab26_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab26_Motion_With_Drag_Forces/lab26_simulation.ipynb`

## 1. Physics and Mathematical Background

Fluid resistance opposes velocity $\vec{v}$:
- **Linear drag (low Reynolds number):** $\vec{F}_d = -b \vec{v}$. A falling body approaches terminal velocity $v_T = \frac{m g}{b}$ exponentially as $v(t) = v_T(1 - e^{-bt/m})$.
- **Quadratic drag (high speed in air):** $\vec{F}_d = -c |\vec{v}|\vec{v}$. In 2D projectile motion, air drag breaks trajectory symmetry and shifts the angle of maximum range below $45^\circ$.

## 2. Worked Demonstration and Reference Plot

The worked example plots 1D velocity approaching terminal velocity under linear drag alongside 2D projectile trajectories in vacuum vs. quadratic air resistance.

![Lab 26 Reference Plot](../../assets/figures/lab26_example.png)

## 3. Coding Tasks in `lab26_solver.py`

1. `falling_linear_drag(mass, b, dt, t_max, g)`: Integrate $m\dot{v} = mg - bv$ and verify $v_T = mg/b$.
2. `projectile_quadratic_drag(v0, angle_deg, c_over_m, dt, g)`: Simulate 2D motion with quadratic drag until ground impact.

## 4. Additional Practice Problems

1. **Optimal Launch Angle with Air Drag:** Sweep launch angles from $20^\circ$ to $60^\circ$ with $c/m = 0.015\text{ m}^{-1}$ and determine which angle maximizes range.
2. **Skydiver Terminal Velocity:** Simulate a $75\text{ kg}$ skydiver with quadratic drag ($c = 0.25\text{ kg/m}$) and compare numerical terminal speed with $\sqrt{mg / c}$.
3. **Exponential Velocity Fit:** Verify $v_T - v(t) \propto e^{-bt/m}$ on a semilog plot for linear drag.
