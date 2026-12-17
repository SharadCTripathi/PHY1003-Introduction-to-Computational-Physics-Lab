# Lab 05: Vector Algebra and Coplanarity

**Module:** 2 (CO1, CO2)  
**How to Run:** `python -m Module2_Mathematical_Physics_I.Lab05_Vector_Representation_Operations.lab05_starter`

From forces and velocities to torque and angular momentum, physics lives in 3D vectors. Today you will write your own vector operations using loops and basic arithmetic before checking them against NumPy.

## 1. Key Vector Formulas

- **Dot product:** $\vec{A}\cdot\vec{B} = \sum_{i=1}^3 A_i B_i = |\vec{A}||\vec{B}|\cos\theta$.
- **Cross product:** $\vec{A}\times\vec{B}$ produces a vector perpendicular to both $\vec{A}$ and $\vec{B}$.
- **Scalar triple product:** $|\vec{u}\cdot(\vec{v}\times\vec{w})|$ equals the volume of the parallelepiped formed by the three vectors. If that volume is zero, all three vectors lie in the same plane (**coplanar**).

## 2. Worked Example and Reference Plot

Run `lab05_starter.py` to draw two 3D vectors with their resultant $\vec{A} + \vec{B}$, and verify numerically that a particle on a helical path $\vec{r}(t) = (4\cos t,\, 4\sin t,\, 6t)$ moves at constant speed:

![Lab 05 Reference Plot](../../assets/figures/lab05_example.png)

## 3. Your Coding Tasks in `lab05_starter.py`

1. `dot_product_scratch(a, b)` and `angle_between_deg(a, b)`: Compute the dot product and angle using loops.
2. `cross_product_scratch(a, b)`: Compute the 3D cross product without `np.cross`.
3. `are_coplanar(u, v, w, tol)`: Check coplanarity using your dot and cross products.

## 4. Extra Practice Problems

1. **Vector Triple Product:** Verify numerically for three arbitrary 3D vectors that $\vec{A}\times(\vec{B}\times\vec{C}) = (\vec{A}\cdot\vec{C})\vec{B} - (\vec{A}\cdot\vec{B})\vec{C}$.
2. **Parallelepiped Volume:** Find the volume spanned by $\vec{u} = 2\hat{i} + \hat{j} + 3\hat{k}$, $\vec{v} = -\hat{i} + 3\hat{j} + 2\hat{k}$, and $\vec{w} = \hat{i} + \hat{j} - 2\hat{k}$.
3. **Curve Kinematics:** For $\vec{r}(t) = (t^3 + 1)\hat{i} + t^2\hat{j} + (2t + 5)\hat{k}$, compute $\vec{v}(t)$ and $\vec{a}(t)$ numerically at $t = 1.0\text{ s}$.
4. **Torque About the Origin:** Compute $\vec{\tau} = \vec{r} \times \vec{F}$ for $\vec{F} = -2\hat{i} + 3\hat{j} + 4\hat{k}\text{ N}$ acting at $\vec{r} = 5\hat{i} + 4\hat{j} + 3\hat{k}\text{ m}$.
