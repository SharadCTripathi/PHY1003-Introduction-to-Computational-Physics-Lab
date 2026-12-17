# Lab 05: Vector Representation, Algebra, and Coplanarity

**Module:** 2 (CO1, CO2)  
**Run:** `python -m Module2_Mathematical_Physics_I.Lab05_Vector_Representation_Operations.lab05_starter`

## 1. Physics and Mathematical Background

Vectors describe displacement, velocity, acceleration, force, and angular momentum in three dimensions:
- **Dot product:** $\vec{A}\cdot\vec{B} = \sum_{i=1}^3 A_i B_i = |\vec{A}||\vec{B}|\cos\theta$.
- **Cross product:** $\vec{A}\times\vec{B}$ gives a vector perpendicular to both $\vec{A}$ and $\vec{B}$, used for torque $\vec{\tau} = \vec{r}\times\vec{F}$ and angular momentum $\vec{L} = \vec{r}\times\vec{p}$.
- **Scalar triple product & coplanarity:** Three vectors $\vec{u}, \vec{v}, \vec{w}$ form a parallelepiped of volume $|\vec{u}\cdot(\vec{v}\times\vec{w})|$ and are coplanar if and only if this volume is zero.

## 2. Worked Demonstration and Reference Plot

The worked example plots two 3D vectors and their resultant $\vec{A} + \vec{B}$ alongside the speed and acceleration magnitude of a particle moving along $\vec{r}(t) = (4\cos t,\, 4\sin t,\, 6t)$.

![Lab 05 Reference Plot](../../assets/figures/lab05_example.png)

## 3. Coding Tasks in `lab05_starter.py`

1. `dot_product_scratch(a, b)` and `angle_between_deg(a, b)`: Compute scalar product and angle using explicit loops.
2. `cross_product_scratch(a, b)`: Compute 3D cross product without `np.cross`.
3. `are_coplanar(u, v, w, tol)`: Test coplanarity via the scalar triple product.

## 4. Additional Practice Problems

1. **Vector Triple Product Identity:** Verify numerically for three arbitrary 3D vectors that $\vec{A}\times(\vec{B}\times\vec{C}) = (\vec{A}\cdot\vec{C})\vec{B} - (\vec{A}\cdot\vec{B})\vec{C}$.
2. **Parallelepiped Volume:** Compute the volume spanned by $\vec{u} = 2\hat{i} + \hat{j} + 3\hat{k}$, $\vec{v} = -\hat{i} + 3\hat{j} + 2\hat{k}$, and $\vec{w} = \hat{i} + \hat{j} - 2\hat{k}$.
3. **Parametric Curve Kinematics:** For $\vec{r}(t) = (t^3 + 1)\hat{i} + t^2\hat{j} + (2t + 5)\hat{k}$, compute $\vec{v}(t)$ and $\vec{a}(t)$ numerically at $t = 1.0\text{ s}$.
4. **Moment of a Force:** Compute torque $\vec{\tau} = \vec{r} \times \vec{F}$ about the origin for $\vec{F} = -2\hat{i} + 3\hat{j} + 4\hat{k}\text{ N}$ acting at $\vec{r} = 5\hat{i} + 4\hat{j} + 3\hat{k}\text{ m}$.
