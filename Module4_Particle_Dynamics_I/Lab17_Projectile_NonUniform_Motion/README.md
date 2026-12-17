# Lab 17: Projectile Motion and Target Shooting

**Module:** 4 (CO1, CO2, CO3, CO4) - *Syllabus Hands-On Session 3*  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab17_Projectile_NonUniform_Motion.lab17_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab17_Projectile_NonUniform_Motion/lab17_simulation.ipynb`

Projectile motion is our classic testing ground for 2D kinematics. In this lab, we go beyond flat ground to handle launches from elevated platforms and solve for the exact launch speed needed to hit an elevated target.

## 1. Equations of Motion

Launched from $(0, h_0)$ with speed $v_0$ at angle $\theta$:
$$x(t) = (v_0 \cos\theta) t, \qquad y(t) = h_0 + (v_0 \sin\theta) t - \frac{1}{2}g t^2$$
On level ground ($h_0 = 0$), range $R = \frac{v_0^2 \sin(2\theta)}{g}$ peaks at $45^\circ$, while peak height is $y_{\max} = \frac{v_0^2 \sin^2\theta}{2g}$.

## 2. Worked Example and Reference Plot

Run `lab17_solver.py` to plot trajectories across launch angles $15^\circ$ to $75^\circ$ and see clearly how range peaks at $45^\circ$ while maximum height keeps climbing toward $90^\circ$:

![Lab 17 Reference Plot](../../assets/figures/lab17_example.png)

## 3. Your Coding Tasks in `lab17_solver.py`

1. `projectile_from_height(v0, angle_deg, h0, n_pts, g)`: Compute time of flight, peak height, range, and `(x, y)` arrays.
2. `angle_for_range_eq_max_height()`: Find the launch angle where horizontal range equals maximum height ($R = y_{\max}$).
3. `solve_launch_speed_for_target(target_x, target_y, angle_deg, g)`: Compute the required initial speed $v_0$ to hit $(30\text{ m}, 1.8\text{ m})$ at $35^\circ$.

## 4. Extra Practice Problems

1. **Cannonball Angle Sweep:** For $v_0 = 260\text{ m/s}$, tabulate range and maximum height from $15^\circ$ to $75^\circ$ in $3^\circ$ steps.
2. **Elevated Launch:** A ball is thrown from $h_0 = 5\text{ m}$ at $v_0 = 20\text{ m/s}$, $\theta = 30^\circ$. Compute $t_f$, $y_{\max}$, $R$, and position at $t = 1\text{ s}$.
3. **Complementary Angles:** Plot $30^\circ$ and $60^\circ$ trajectories together and compare their landing locations and flight times.
