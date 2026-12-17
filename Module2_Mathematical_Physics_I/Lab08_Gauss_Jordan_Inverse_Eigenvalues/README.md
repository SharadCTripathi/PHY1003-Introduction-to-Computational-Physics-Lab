# Lab 08: Gauss-Jordan Matrix Inverse and Eigenvalue Problems

**Module:** 2 (CO1, CO2, CO3)  
**Run:** `python -m Module2_Mathematical_Physics_I.Lab08_Gauss_Jordan_Inverse_Eigenvalues.lab08_starter`

## 1. Physics and Mathematical Background

- **Gauss-Jordan inversion:** Augment $[A \mid I]$ and apply elementary row operations with partial pivoting until the left block becomes $I$; the right block becomes $A^{-1}$.
- **Eigenvalue problem ($A \mathbf{v} = \lambda \mathbf{v}$):** Eigenvalues and eigenvectors determine principal axes of inertia, coupled normal-mode frequencies, and quantum energy levels. Power iteration repeatedly multiplies $\mathbf{v}_{k+1} = \frac{A\mathbf{v}_k}{\|A\mathbf{v}_k\|}$ to isolate the dominant eigenvalue.

## 2. Worked Demonstration and Reference Plot

The worked example transforms the unit circle by a $2 \times 2$ matrix $A$ and overlays its eigenvectors, illustrating geometrically how eigenvectors remain invariant in direction and scale by their eigenvalues.

![Lab 08 Reference Plot](../../assets/figures/lab08_example.png)

## 3. Coding Tasks in `lab08_starter.py`

1. `gauss_jordan_inverse(A)`: Compute $A^{-1}$ from scratch with partial pivoting (raising `ValueError` for singular matrices).
2. `solve_matrix_equation(A, C)`: Solve $A B = C$ for $B$ using `gauss_jordan_inverse`.
3. `power_iteration(A, max_iter, tol)`: Compute the dominant eigenvalue and unit eigenvector.

## 4. Additional Practice Problems

1. **Symmetric $3 \times 3$ Spectrum:** Compute all eigenvalues and eigenvectors of $\begin{bmatrix}6 & 2 & 1 \\ 2 & 6 & 2 \\ 1 & 2 & 6\end{bmatrix}$ and verify orthogonality of eigenvectors.
2. **Matrix Equation:** Given $A = \begin{bmatrix}3 & 2 & 2 \\ 1 & 3 & 1 \\ 5 & 4 & 4\end{bmatrix}$ and $C = \begin{bmatrix}3 & 4 & 2 \\ 1 & 6 & 1 \\ 5 & 6 & 4\end{bmatrix}$, find $B$ such that $AB = C$.
3. **2D Rotation Matrix:** Verify that a rotation matrix $R(\theta)$ preserves vector lengths and has eigenvalues $e^{\pm i\theta}$.
