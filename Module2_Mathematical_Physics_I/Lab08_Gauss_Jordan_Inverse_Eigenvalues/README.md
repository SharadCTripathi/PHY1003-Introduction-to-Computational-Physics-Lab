# Lab 08: Gauss-Jordan Inverse and Eigenvalue Problems

**Module:** 2 (CO1, CO2, CO3)  
**How to Run:** `python -m Module2_Mathematical_Physics_I.Lab08_Gauss_Jordan_Inverse_Eigenvalues.lab08_starter`

In physics, eigenvectors mark special directions—such as principal axes of rotation or normal modes of vibration—where a matrix transformation simply stretches or shrinks a vector without rotating it. Today we invert matrices with Gauss-Jordan elimination and find dominant eigenvalues with Power Iteration.

## 1. Key Methods

- **Gauss-Jordan Inversion:** Place $[A \mid I]$ side by side and perform row operations (with partial pivoting) until the left half becomes $I$. The right half is then $A^{-1}$.
- **Power Iteration ($A \mathbf{v} = \lambda \mathbf{v}$):** Starting from a guess $\mathbf{v}_0$, repeating $\mathbf{v}_{k+1} = \frac{A\mathbf{v}_k}{\|A\mathbf{v}_k\|}$ converges toward the eigenvector with the largest $|\lambda|$.

## 2. Worked Example and Reference Plot

Run `lab08_starter.py` to see how a symmetric $2 \times 2$ matrix maps the unit circle into an ellipse whose major and minor axes align directly with its eigenvectors:

![Lab 08 Reference Plot](../../assets/figures/lab08_example.png)

## 3. Your Coding Tasks in `lab08_starter.py`

1. `gauss_jordan_inverse(A)`: Compute $A^{-1}$ from scratch with partial pivoting (raising `ValueError` if singular).
2. `solve_matrix_equation(A, C)`: Find matrix $B$ such that $AB = C$ using your inverse.
3. `power_iteration(A, max_iter, tol)`: Return the dominant eigenvalue and unit eigenvector.

## 4. Extra Practice Problems

1. **Symmetric Spectrum:** Compute all eigenvalues and eigenvectors of $\begin{bmatrix}6 & 2 & 1 \\ 2 & 6 & 2 \\ 1 & 2 & 6\end{bmatrix}$ and check that distinct eigenvectors are orthogonal.
2. **Matrix Equation:** Given $A = \begin{bmatrix}3 & 2 & 2 \\ 1 & 3 & 1 \\ 5 & 4 & 4\end{bmatrix}$ and $C = \begin{bmatrix}3 & 4 & 2 \\ 1 & 6 & 1 \\ 5 & 6 & 4\end{bmatrix}$, find $B$ satisfying $AB = C$.
3. **Rotation Matrix:** Verify numerically that a 2D rotation matrix $R(\theta)$ preserves vector lengths and has eigenvalues $e^{\pm i\theta}$.
