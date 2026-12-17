# Lab 07: Matrix Multiplication and Gaussian Elimination

**Module:** 2 (CO1, CO2, CO3)  
**How to Run:** `python -m Module2_Mathematical_Physics_I.Lab07_Matrix_Operations_Gauss_Elimination.lab07_starter`

Linear systems $A \mathbf{x} = \mathbf{b}$ appear whenever multiple springs, electrical loops, or curve-fitting parameters depend on one another. Today you will write matrix multiplication using loops and build a Gaussian elimination solver with partial pivoting.

## 1. Key Methods

- **Loop Matrix Product:** For $A \in \mathbb{R}^{m\times n}$ and $B \in \mathbb{R}^{n\times p}$, each entry is $C_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj}$.
- **Symmetric Split:** Any square matrix splits uniquely into $A = S + K$, where $S = \frac{1}{2}(A + A^T)$ is symmetric and $K = \frac{1}{2}(A - A^T)$ is skew-symmetric.
- **Partial Pivoting:** Before eliminating column $k$, swap row $k$ with the row having the largest $|M_{ik}|$ below it. That prevents division by zero and keeps rounding error small.

## 2. Worked Example and Reference Plot

Run `lab07_starter.py` to solve a 3-mass coupled spring static equilibrium system $K\mathbf{x} = \mathbf{f}$ and visualize both the stiffness matrix $K$ and the resulting displacements:

![Lab 07 Reference Plot](../../assets/figures/lab07_example.png)

## 3. Your Coding Tasks in `lab07_starter.py`

1. `matmul_loops(A, B)`: Multiply two matrices using nested `for` loops (without `@` or `np.matmul`).
2. `symmetric_skew_split(A)`: Return `(S, K)` for any square matrix `A`.
3. `gauss_elimination_solve(A, b)`: Solve $A\mathbf{x} = \mathbf{b}$ using partial pivoting and back-substitution.

## 4. Extra Practice Problems

1. **Three-Equation Linear System:** Solve $2x + 3y - z = 5$, $4x - y + 2z = 6$, $-x + 5y + 3z = 7$ using your solver and print the residual $\|A\mathbf{x} - \mathbf{b}\|$.
2. **Zero-Pivot Test:** Test your pivoting logic on $x + y + z = 3$, $x + y + 2z = 4$, $2x + 3y + z = 6$ (where naive elimination without pivoting divides by zero).
3. **Timing Loops vs. NumPy:** Compare how long `matmul_loops` takes versus `A @ B` on $100 \times 100$ random matrices.
