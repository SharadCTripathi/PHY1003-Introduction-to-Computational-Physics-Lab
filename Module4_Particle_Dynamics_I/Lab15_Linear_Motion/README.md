# Lab 15: 1D Linear Motion and Bouncing Ball Simulation

**Module:** 4 (CO1, CO2, CO3, CO4)  
**Solver:** `python -m Module4_Particle_Dynamics_I.Lab15_Linear_Motion.lab15_solver`  
**Notebook:** `jupyter notebook Module4_Particle_Dynamics_I/Lab15_Linear_Motion/lab15_simulation.ipynb`

Welcome to Module 4! Starting here, you will write your physics solver in `.py` first and then explore it interactively in a local Jupyter Notebook. In this first dynamics lab, we simulate 1D acceleration, integrate velocity sensor records, and model a bouncing ball.

## 1. The Physics Behind the Motion

- Under constant acceleration $a$: $v(t) = v_0 + a t$ and $x(t) = x_0 + v_0 t + \frac{1}{2}a t^2$.
- When given velocity readings $(t_i, v_i)$ from sensors, integrating $\int v(t)\,dt$ recovers the total distance travelled.
- When a bouncing ball hits the floor ($y \le 0$), it reverses direction with coefficient of restitution $e$: $v \leftarrow -e v$.

## 2. Worked Example and Reference Plot

Run `lab15_solver.py` (or open `lab15_simulation.ipynb`) to compare an elastic ball ($e = 1.0$) against an inelastic ball ($e = 0.8$) dropped from $19.6\text{ m}$:

![Lab 15 Reference Plot](../../assets/figures/lab15_example.png)

## 3. Your Coding Tasks in `lab15_solver.py`

1. `estimate_runway_kinematics(v_knots, time_s)`: Convert takeoff speed from knots to $\text{m/s}$ and compute acceleration and minimum runway length.
2. `integrate_velocity_sensor_data(t_arr, v_arr)`: Estimate total distance from sensor samples.
3. `simulate_bouncing_ball(h0, restitution, dt, t_max, g)`: Simulate vertical bounce height and velocity over time.

## 4. Extra Practice Problems

1. **Cheetah Sprint:** A cheetah starts from rest and sprints $45\text{ m}$ linearly to reach $72\text{ km/h}$. Find its average acceleration and displacement at $t = 3.5\text{ s}$.
2. **Road Sensor Log:** Estimate total distance travelled over 14 minutes for $(t, v) = [(2, 10), (4, 18), (6, 25), (8, 29), (10, 32), (12, 20), (14, 11)]$.
3. **Peak Decay Check:** For $e = 0.75$, record the peak height after each bounce $n$ and verify $h_n = e^{2n} h_0$.
