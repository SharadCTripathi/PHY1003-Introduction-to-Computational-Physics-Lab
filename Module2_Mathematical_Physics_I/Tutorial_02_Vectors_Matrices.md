# Tutorial 02 – Vector Calculus & Matrix Algorithm Design

Complete before Labs 05–08:

1. **Flowcharts:**
   - Draw a flowchart to compute the **vector cross product** $\vec{A} \times \vec{B}$ without built-in NumPy functions.
   - Draw a flowchart to compute the **volume of a parallelepiped** formed by $\vec{u}, \vec{v}, \vec{w}$ and test coplanarity.
2. **Vector Fields:**
   - Show whether $\vec{V} = (\sin y + z)\hat{i} + (x\cos y - z)\hat{j} + (x - y)\hat{k}$ is irrotational/conservative.
   - Find $a$ such that $\vec{A} = (x + 3y)\hat{i} + (y - 2z)\hat{j} + (x + az)\hat{k}$ is solenoidal.
3. **Loop-Based Matrix Multiplication & Gauss-Jordan Inverse:**
   - Write an algorithm to multiply $[A]_{m\times n}$ and $[B]_{n\times p}$ using explicit nested loops.
   - Invert $\begin{bmatrix}2 & 1 & 1 \\ 1 & 3 & 2 \\ 1 & 0 & 0\end{bmatrix}$ step-by-step using Gauss-Jordan row operations.
4. **Eigenvalues & Vector Script:** Find the characteristic polynomial and eigenvalues of $\begin{bmatrix}3 & 1 & 1 \\ 2 & 4 & 2 \\ 1 & 1 & 3\end{bmatrix}$, and write a short Python script to compute the dot product and angle (in degrees) between two 3D vectors.
