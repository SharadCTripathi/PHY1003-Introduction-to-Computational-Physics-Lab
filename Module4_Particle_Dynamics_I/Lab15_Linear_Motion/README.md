# Lab 15: 1D Linear Motion and Bouncing Ball Simulation

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab15_Linear_Motion.lab15_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab15_Linear_Motion/lab15_simulation.ipynb`

## 1. Physics and Mathematical Background

One-dimensional motion under acceleration $a(t)$ obeys $\frac{dx}{dt} = v$ and $\frac{dv}{dt} = a$.
- For constant acceleration: $v(t) = v_0 + a t$ and $x(t) = x_0 + v_0 t + \frac{1}{2}a t^2$.
- For discrete velocity sensor data $(t_i, v_i)$, displacement is recovered via trapezoidal integration: $\Delta x = \int v(t)\,dt$.
- For an inelastic bouncing ball hitting the ground ($y \le 0$), the velocity reverses and scales by the coefficient of restitution $e$: $v \leftarrow -e v$.

## 2. Worked Demonstration and Reference Plot

The worked example simulates a bouncing ball dropped from $h_0 = 19.6\text{ m}$ for elastic ($e = 1.0$) and inelastic ($e = 0.8$) collisions with the ground, plotting both height $y(t)$ and velocity $v(t)$.

![Lab 15 Reference Plot](../../assets/figures/lab15_example.png)

## 3. Coding Tasks in `lab15_solver.py`

1. `estimate_runway_kinematics(v_knots, time_s)`: Compute takeoff acceleration and minimum runway length.
2. `integrate_velocity_sensor_data(t_arr, v_arr)`: Compute total distance travelled from sensor velocity samples.
3. `simulate_bouncing_ball(h0, restitution, dt, t_max, g)`: Simulate vertical bounce height and velocity over time.

## 4. Additional Practice Problems

1. **Cheetah Sprint:** A cheetah starts from rest and covers $45\text{ m}$ linearly to reach $72\text{ km/h}$. Compute its average acceleration and displacement at $t = 3.5\text{ s}$.
2. **Sensor Distance:** Given $(t, v) = [(2, 10), (4, 18), (6, 25), (8, 29), (10, 32), (12, 20), (14, 11)]$ (minutes, m/min), estimate total distance travelled.
3. **Bounce Energy Decay:** For $e = 0.75$, plot peak height vs. bounce number $n$ and verify $h_n = e^{2n} h_0$.
