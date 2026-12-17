# Lab 06: Gradient, Divergence, Curl, and Conservative Fields

**Module:** 2 (CO1, CO2)  
**Run:** `python -m Module2_Mathematical_Physics_I.Lab06_Scalar_Vector_Products_Fields.lab06_starter`

## 1. Physics and Mathematical Background

Vector differential operators characterize spatial variation in scalar and vector fields:
- **Gradient ($\nabla \phi$):** Points in the direction of steepest ascent of scalar field $\phi(x, y, z)$.
- **Divergence ($\nabla \cdot \vec{F}$):** Measures local outward flux density. A field with $\nabla \cdot \vec{F} = 0$ is **solenoidal** (for example, magnetic fields $\vec{B}$).
- **Curl ($\nabla \times \vec{F}$):** Measures local circulation/rotation. A smooth force field with $\nabla \times \vec{F} = \vec{0}$ on a simply connected domain is **irrotational / conservative** ($\vec{F} = -\nabla U$).

## 2. Worked Demonstration and Reference Plot

The worked example contrasts a divergence-nonzero source field $\vec{F}(x, y) = (x, y)$ with a divergence-free rotational vortex field $\vec{F}(x, y) = (-y, x)$.

![Lab 06 Reference Plot](../../assets/figures/lab06_example.png)

## 3. Coding Tasks in `lab06_starter.py`

1. `numerical_gradient_3d(phi_fn, x, y, z, h)`: Compute $[\partial_x \phi, \partial_y \phi, \partial_z \phi]$ via central differences.
2. `numerical_divergence(field_fn, x, y, z, h)` and `numerical_curl(field_fn, x, y, z, h)`.
3. `classify_vector_field(field_fn, points, tol)`: Determine whether a vector field is solenoidal and/or irrotational across a set of test points.

## 4. Additional Practice Problems

1. **Solenoidal Parameter:** Determine the constant $a$ numerically and analytically such that $\vec{A} = (x + 3y)\hat{i} + (y - 2z)\hat{j} + (x + az)\hat{k}$ is solenoidal.
2. **Vector Identity Verification:** Verify numerically at random points that $\nabla \times (\nabla \phi) = \vec{0}$ and $\nabla \cdot (\nabla \times \vec{A}) = 0$.
3. **Central Scalar Gradient:** Verify $\nabla (1/r^n) = -\frac{n}{r^{n+2}}\vec{r}$ numerically for $n = 1, 2, 3$ at $(1, 2, 2)$.
4. **Directional Rate of Change:** Compute $\vec{A} \cdot (\nabla \phi)$ for $\vec{A} = 2yz\hat{i} - x^2z\hat{j} + xz^2\hat{k}$ and $\phi = 2x^2 y z^3$.
