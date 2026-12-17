# Lab 06: Gradient, Divergence, Curl, and Conservative Fields

**Module:** 2 (CO1, CO2)  
**How to Run:** `python -m Module2_Mathematical_Physics_I.Lab06_Scalar_Vector_Products_Fields.lab06_starter`

How do we test from code whether a force field is conservative or whether a vector field has sources or vortices? We compute its **gradient**, **divergence**, and **curl** numerically!

## 1. What Each Operator Tells Us Physically

- **Gradient ($\nabla \phi$):** Points uphill along the steepest increase of a scalar field $\phi(x, y, z)$.
- **Divergence ($\nabla \cdot \vec{F}$):** Measures whether arrows spread outward (source) or converge inward (sink). If $\nabla \cdot \vec{F} = 0$, the field is **solenoidal**.
- **Curl ($\nabla \times \vec{F}$):** Measures local rotation/swirl. A smooth force field with $\nabla \times \vec{F} = \vec{0}$ everywhere is **irrotational (conservative)**, meaning potential energy $U$ exists such that $\vec{F} = -\nabla U$.

## 2. Worked Example and Reference Plot

Run `lab06_starter.py` to compare a radial source field $\vec{F}(x, y) = (x, y)$ side by side with a swirling vortex field $\vec{F}(x, y) = (-y, x)$:

![Lab 06 Reference Plot](../../assets/figures/lab06_example.png)

## 3. Your Coding Tasks in `lab06_starter.py`

1. `numerical_gradient_3d(phi_fn, x, y, z, h)`: Estimate $[\partial_x \phi, \partial_y \phi, \partial_z \phi]$ using central differences.
2. `numerical_divergence(field_fn, x, y, z, h)` and `numerical_curl(field_fn, x, y, z, h)`: Compute divergence and curl numerically.
3. `classify_vector_field(field_fn, points, tol)`: Test whether a field is solenoidal and/or irrotational across a list of 3D points.

## 4. Extra Practice Problems

1. **Make a Field Solenoidal:** Find the constant $a$ such that $\vec{A} = (x + 3y)\hat{i} + (y - 2z)\hat{j} + (x + az)\hat{k}$ has zero divergence, and check your answer in Python.
2. **Vector Calculus Identities:** Check numerically at several random points that $\nabla \times (\nabla \phi) = \vec{0}$ and $\nabla \cdot (\nabla \times \vec{A}) = 0$.
3. **Inverse-Power Gradients:** Verify numerically that $\nabla (1/r^n) = -\frac{n}{r^{n+2}}\vec{r}$ for $n = 1, 2, 3$ at $(1, 2, 2)$.
4. **Directional Rate:** Compute $\vec{A} \cdot (\nabla \phi)$ at $(1, 1, 1)$ for $\vec{A} = 2yz\hat{i} - x^2z\hat{j} + xz^2\hat{k}$ and $\phi = 2x^2 y z^3$.
