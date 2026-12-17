"""Lab 08: Gauss-Jordan Matrix Inverse and Eigenvalue Problems.

Run from the repository root:
    python -m Module2_Mathematical_Physics_I.Lab08_Gauss_Jordan_Inverse_Eigenvalues.lab08_starter
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_eigen_geometry(output_path=None) -> None:
    """Visualize how a 2x2 matrix maps the unit circle and scales its eigenvectors."""
    mat = np.array([[2.5, 0.8], [0.8, 1.5]])
    eigvals, eigvecs = np.linalg.eig(mat)
    print("Worked eigenvalues:", np.round(eigvals, 4))

    theta = np.linspace(0.0, 2.0 * np.pi, 200)
    unit_circle = np.vstack([np.cos(theta), np.sin(theta)])
    ellipse = mat @ unit_circle

    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot(unit_circle[0], unit_circle[1], "--", color="gray", label="Unit circle")
    ax.plot(ellipse[0], ellipse[1], color="navy", linewidth=2, label="Mapped ellipse A x")
    for idx in range(2):
        vec = eigvals[idx] * eigvecs[:, idx]
        ax.quiver(0, 0, vec[0], vec[1], angles="xy", scale_units="xy", scale=1, color="crimson",
                  label=f"Eigenvector {idx + 1} (lam={eigvals[idx]:.2f})")
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.set_title("Lab 08: Geometric Action of Eigenvalues and Eigenvectors")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.35)
    ax.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab08", "lab08_worked_eigen.png")


def gauss_jordan_inverse(A: np.ndarray) -> np.ndarray:
    """Compute matrix inverse of square matrix A using Gauss-Jordan elimination with pivoting."""
    # TODO: Build augmented [A | I], pivot on max |col|, scale pivot row, eliminate all other rows.
    raise NotImplementedError("Implement gauss_jordan_inverse")


def solve_matrix_equation(A: np.ndarray, C: np.ndarray) -> np.ndarray:
    """Find matrix B such that A @ B = C using gauss_jordan_inverse(A)."""
    # TODO: Return gauss_jordan_inverse(A) @ C.
    raise NotImplementedError("Implement solve_matrix_equation")


def power_iteration(A: np.ndarray, max_iter: int = 500, tol: float = 1e-10) -> tuple[float, np.ndarray]:
    """Return (dominant_eigenvalue, unit_eigenvector) of A using Power Iteration."""
    # TODO: Start with ones vector, normalize, compute Rayleigh quotient lam = v^T A v until |d_lam| < tol.
    raise NotImplementedError("Implement power_iteration")


def main() -> None:
    worked_example_eigen_geometry()

    def check_inverse() -> None:
        a = np.array([[2.0, 1.0, 1.0], [1.0, 3.0, 2.0], [1.0, 0.0, 0.0]])
        inv_a = gauss_jordan_inverse(a)
        assert_allclose(inv_a @ a, np.eye(3), atol=1e-8, label="A^-1 @ A == I")

    def check_ab_eq_c() -> None:
        a = np.array([[3.0, 2.0, 2.0], [1.0, 3.0, 1.0], [5.0, 4.0, 4.0]])
        c = np.array([[3.0, 4.0, 2.0], [1.0, 6.0, 1.0], [5.0, 6.0, 4.0]])
        b = solve_matrix_equation(a, c)
        assert_allclose(a @ b, c, atol=1e-8, label="A @ B == C")

    def check_power() -> None:
        a = np.array([[3.0, 1.0, 1.0], [2.0, 4.0, 2.0], [1.0, 1.0, 3.0]])
        lam, vec = power_iteration(a)
        assert_allclose(lam, 6.0, rtol=1e-6, label="dominant eigenvalue")
        assert_allclose(a @ vec, lam * vec, rtol=1e-5, label="A v == lam v")

    run_task("Task 1: gauss_jordan_inverse", check_inverse)
    run_task("Task 2: solve_matrix_equation (AB = C)", check_ab_eq_c)
    run_task("Task 3: power_iteration", check_power)


if __name__ == "__main__":
    main()
