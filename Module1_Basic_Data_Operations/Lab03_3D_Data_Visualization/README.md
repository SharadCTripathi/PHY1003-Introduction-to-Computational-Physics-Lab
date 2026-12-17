# Lab 03: Three-Dimensional Data Visualization and Scalar Fields

**Module:** 1 (CO2)  
**Run:** `python -m Module1_Basic_Data_Operations.Lab03_3D_Data_Visualization.lab03_starter`

## 1. Physics and Mathematical Background

Many physical systems depend on two or three spatial coordinates, such as electrostatic potentials $V(x, y)$, standing-wave amplitudes $z(x, y)$, and particle trajectories $\vec{r}(t) = (x(t), y(t), z(t))$.

In NumPy, `X, Y = np.meshgrid(x, y)` creates 2D coordinate matrices so scalar fields $Z = f(X, Y)$ can be evaluated vectorially and displayed using 3D surface plots (`plot_surface`) or 2D contour maps (`contourf`).

For a smooth surface $f(x, y, z) = 0$, the outward unit normal vector at $(x_0, y_0, z_0)$ is:
$$\hat{n} = \frac{\nabla f}{\|\nabla f\|}$$

## 2. Worked Demonstration and Reference Plot

The worked example visualizes a damped 2D wave packet $z(x, y) = e^{-(x^2 + y^2)/3}\cos(2x)$ as both a 3D surface and a filled contour map.

![Lab 03 Reference Plot](../../assets/figures/lab03_example.png)

## 3. Coding Tasks in `lab03_starter.py`

1. `evaluate_paraboloid_surface(x_vals, y_vals)`: Compute `X, Y, Z` for $Z = X^2 + Y^2$.
2. `plot_surface_and_contour(X, Y, Z)`: Plot the 3D paraboloid and its 2D contour levels side by side.
3. `unit_normal_to_paraboloid(x0, y0)`: Compute the unit normal vector to $z = x^2 + y^2$ at $(x_0, y_0, x_0^2 + y_0^2)$.

## 4. Additional Practice Problems

1. **Helical Magnetic Motion:** Plot the 3D trajectory $x = 4\cos(t)$, $y = 4\sin(t)$, $z = 6t$ for $t \in [0, 4\pi]$ and mark the points at $t = 0$ and $t = \pi/2$.
2. **Electrostatic Dipole Potential:** Plot $V(x, y) = \frac{1}{\sqrt{(x-1)^2 + y^2 + 0.1}} - \frac{1}{\sqrt{(x+1)^2 + y^2 + 0.1}}$ using `contourf` and `plot_surface`.
3. **Saddle Surface:** Visualize the hyperbolic paraboloid $z = x^2 - y^2$ on $[-3, 3] \times [-3, 3]$ and verify its saddle point at the origin.
