# Lab 07: Loop Matrix Multiplication, Symmetric Split, and Gauss Elimination

**Module:** 2 (CO1, CO2, CO3)  
**Run:** `python -m Module2_Mathematical_Physics_I.Lab07_Matrix_Operations_Gauss_Elimination.lab07_starter`

## 1. Physics and Mathematical Background

Linear systems $A \mathbf{x} = \mathbf{b}$ govern DC resistor networks, coupled spring equilibria, and least-squares normal equations.

- **Matrix product:** $C_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj}$ for $A \in \mathbb{R}^{m\times n}$ and $B \in \mathbb{R}^{n\times p}$.
- **Symmetric / skew-symmetric split:** Any square matrix $A$ decomposes uniquely into $A = S + K$ where $S = \frac{1}{2}(A + A^T)$ and $K = \frac{1}{2}(A - A^T)$.
- **Gaussian elimination with partial pivoting:** Swapping the current row with the row having the largest absolute pivot avoids division by zero and reduces floating-point round-off error before back-substitution.

## 2. Worked Demonstration and Reference Plot

The worked example solves a 3-mass coupled static spring chain ($K \mathbf{x} = \mathbf{f}$) and plots the stiffness matrix $K$ alongside the equilibrium displacements of each mass.

![Lab 07 Reference Plot](../../assets/figures/lab07_example.png)

## 3. Coding Tasks in `lab07_starter.py`

1. `matmul_loops(A, B)`: Multiply two matrices using nested `for` loops (without `@` or `np.matmul`).
2. `symmetric_skew_split(A)`: Decompose square matrix $A$ into symmetric and skew-symmetric parts.
3. `gauss_elimination_solve(A, b)`: Solve $A \mathbf{x} = \mathbf{b}$ using partial pivoting and back-substitution.

## 4. Additional Practice Problems

1. **Three-Equation System:** Solve $2x + 3y - z = 5$, $4x - y + 2z = 6$, $-x + 5y + 3z = 7$ using your Gaussian elimination function and verify the residual $\|A\mathbf{x} - \mathbf{b}\|$.
2. **Zero-Pivot Stress Test:** Test your solver on $x + y + z = 3$, $x + y + 2z = 4$, $2x + 3y + z = 6$ where a solver without row pivoting fails.
3. **Runtime Comparison:** Compare the execution time of triple-loop `matmul_loops` vs. `A @ B` for $100 \times 100$ matrices.
