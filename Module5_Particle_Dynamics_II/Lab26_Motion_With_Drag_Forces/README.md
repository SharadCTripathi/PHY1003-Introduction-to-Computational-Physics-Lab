# Lab 26: Motion with Linear and Quadratic Drag Forces

**Module:** 5 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module5_Particle_Dynamics_II.Lab26_Motion_With_Drag_Forces.lab26_solver`  
**Notebook:** `jupyter notebook Module5_Particle_Dynamics_II/Lab26_Motion_With_Drag_Forces/lab26_simulation.ipynb`

In our final lab, we move from idealized vacuum kinematics to realistic motion through air and fluids, where resistive drag limits falling speeds and reshapes projectile paths.

## 1. Linear vs. Quadratic Drag

- **Linear drag ($\vec{F}_d = -b \vec{v}$):** Typical of small objects moving slowly in viscous fluids. A falling body approaches terminal velocity $v_T = \frac{m g}{b}$ exponentially: $v(t) = v_T(1 - e^{-bt/m})$.
- **Quadratic drag ($\vec{F}_d = -c |\vec{v}|\vec{v}$):** Typical of balls and projectiles in air. Notice how the projectile arc becomes steeper on the way down, shifting the optimal launch angle below $45^\circ$.

## 2. Worked Example and Reference Plot

Run `lab26_solver.py` to plot both terminal velocity under linear drag and a direct comparison of vacuum vs. quadratic air-drag projectile trajectories:

![Lab 26 Reference Plot](../../assets/figures/lab26_example.png)

## 3. Your Coding Tasks in `lab26_solver.py`

1. `falling_linear_drag(mass, b, dt, t_max, g)`: Integrate $m\dot{v} = mg - bv$ and check terminal speed $v_T$.
2. `projectile_quadratic_drag(v0, angle_deg, c_over_m, dt, g)`: Simulate 2D projectile flight under quadratic air resistance until impact.

## 4. Extra Practice Problems

1. **Optimal Launch Angle in Air:** Sweep launch angles from $20^\circ$ to $60^\circ$ with $c/m = 0.015\text{ m}^{-1}$ and find which angle gives the longest range.
2. **Skydiver Terminal Speed:** Simulate a $75\text{ kg}$ skydiver with $c = 0.25\text{ kg/m}$ and compare your numerical terminal speed with $\sqrt{mg / c}$.
3. **Exponential Approach:** Plot $\ln(v_T - v(t))$ vs. time for linear drag and verify its slope equals $-b/m$.
