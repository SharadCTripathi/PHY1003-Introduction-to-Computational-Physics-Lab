# Tutorial 02: Vector Calculus and Matrix Methods

Work through these steps on paper before starting Labs 05–08:

1. **Vector Flowcharts:**
   - Draw a flowchart to calculate the cross product $\vec{A} \times \vec{B}$ using elementary arithmetic (without calling a built-in cross function).
   - Draw a flowchart to compute the parallelepiped volume $|\vec{u}\cdot(\vec{v}\times\vec{w})|$ and check whether three vectors lie in the same plane.
2. **Test Vector Fields by Hand:**
   - Check whether $\vec{V} = (\sin y + z)\hat{i} + (x\cos y - z)\hat{j} + (x - y)\hat{k}$ is irrotational/conservative.
   - Find the constant $a$ that makes $\vec{A} = (x + 3y)\hat{i} + (y - 2z)\hat{j} + (x + az)\hat{k}$ solenoidal ($\nabla\cdot\vec{A} = 0$).
3. **Matrix Multiplication & Gauss-Jordan:**
   - Write down the triple-loop algorithm to multiply $[A]_{m\times n}$ and $[B]_{n\times p}$.
   - Invert $\begin{bmatrix}2 & 1 & 1 \\ 1 & 3 & 2 \\ 1 & 0 & 0\end{bmatrix}$ step-by-step using Gauss-Jordan row operations.
4. **Eigenvalues & Quick Vector Script:** Find the characteristic polynomial and eigenvalues of $\begin{bmatrix}3 & 1 & 1 \\ 2 & 4 & 2 \\ 1 & 1 & 3\end{bmatrix}$, then write a short Python script on paper to find the dot product and angle (in degrees) between two 3D vectors.
