# Lab 17: Projectile Motion and Target Shooting

**Module:** 4 (CO1, CO2, CO3, CO4) — *Syllabus Hands-On Session 3*  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab17_Projectile_NonUniform_Motion.lab17_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab17_Projectile_NonUniform_Motion/lab17_simulation.ipynb`

## 1. Physics and Mathematical Background

A projectile launched from $(0, h_0)$ with initial speed $v_0$ at angle $\theta$ obeys:
$$x(t) = (v_0 \cos\theta) t, \qquad y(t) = h_0 + (v_0 \sin\theta) t - \frac{1}{2}g t^2$$
When $h_0 = 0$, the horizontal range is $R = \frac{v_0^2 \sin(2\theta)}{g}$ (maximized at $45^\circ$) and maximum height is $y_{\max} = \frac{v_0^2 \sin^2\theta}{2g}$.

## 2. Worked Demonstration and Reference Plot

The worked example sweeps launch angles from $15^\circ$ to $75^\circ$ and plots the parabolic trajectory family alongside a summary of range and maximum height vs. launch angle.

![Lab 17 Reference Plot](../../assets/figures/lab17_example.png)

## 3. Coding Tasks in `lab17_solver.py`

1. `projectile_from_height(v0, angle_deg, h0, n_pts, g)`: Compute flight time, maximum height, range, and trajectory arrays.
2. `angle_for_range_eq_max_height()`: Find the exact angle where $R = y_{\max}$.
3. `solve_launch_speed_for_target(target_x, target_y, angle_deg, g)`: Compute the initial speed needed to hit an elevated target $(x_t, y_t)$.

## 4. Additional Practice Problems

1. **Cannonball Sweep:** For $v_0 = 260\text{ m/s}$, tabulate range and maximum height for angles $15^\circ, 18^\circ, 21^\circ, \dots, 75^\circ$.
2. **Cliff Launch:** A ball is launched from height $h_0 = 5\text{ m}$ at $v_0 = 20\text{ m/s}$, $\theta = 30^\circ$. Compute $t_f$, $y_{\max}$, $R$, and position at $t = 1\text{ s}$.
3. **Complementary Angles:** Show numerically that launch angles $30^\circ$ and $60^\circ$ yield the same level-ground range with different flight times.
