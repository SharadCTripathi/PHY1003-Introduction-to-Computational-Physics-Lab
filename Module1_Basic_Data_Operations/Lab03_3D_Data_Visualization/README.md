# Lab 03: Three-Dimensional Visualization and Scalar Fields

**Module:** 1 (CO2)  
**How to Run:** `python -m Module1_Basic_Data_Operations.Lab03_3D_Data_Visualization.lab03_starter`

Many quantities in physics depend on two or three spatial coordinates—electric potentials $V(x, y)$, wave amplitudes $z(x, y)$, or particle paths $\vec{r}(t) = (x(t), y(t), z(t))$. Today we learn how to build 2D grids with `np.meshgrid` and visualize them clearly.

## 1. Key Ideas

- Use `X, Y = np.meshgrid(x, y)` to turn two 1D coordinate arrays into a full 2D grid.
- Use `plot_surface` when you want to see the 3D shape, and `contourf` when you need to read exact level values cleanly from a 2D map.
- For any smooth surface $f(x, y, z) = 0$, the unit normal vector at a point is $\hat{n} = \frac{\nabla f}{\|\nabla f\|}$.

## 2. Worked Example and Reference Plot

Run `lab03_starter.py` to see a damped 2D wave packet $z(x, y) = e^{-(x^2 + y^2)/3}\cos(2x)$ plotted both as a 3D surface and as a filled contour map:

![Lab 03 Reference Plot](../../assets/figures/lab03_example.png)

## 3. Your Coding Tasks in `lab03_starter.py`

1. `evaluate_paraboloid_surface(x_vals, y_vals)`: Build the grid `(X, Y)` and compute $Z = X^2 + Y^2$.
2. `plot_surface_and_contour(X, Y, Z)`: Plot the 3D paraboloid and its 2D contour lines side by side.
3. `unit_normal_to_paraboloid(x0, y0)`: Return the unit normal vector to $z = x^2 + y^2$ at $(x_0, y_0, x_0^2 + y_0^2)$.

## 4. Extra Practice Problems

1. **Helical Trajectory:** Plot the 3D path $x = 4\cos(t)$, $y = 4\sin(t)$, $z = 6t$ for $t \in [0, 4\pi]$, and mark the particle's position at $t = 0$ and $t = \pi/2$.
2. **Electric Dipole Potential:** Plot $V(x, y) = \frac{1}{\sqrt{(x-1)^2 + y^2 + 0.1}} - \frac{1}{\sqrt{(x+1)^2 + y^2 + 0.1}}$ using both `contourf` and `plot_surface`.
3. **Saddle Surface:** Plot $z = x^2 - y^2$ on $[-3, 3] \times [-3, 3]$ and inspect its shape near $(0, 0)$.
