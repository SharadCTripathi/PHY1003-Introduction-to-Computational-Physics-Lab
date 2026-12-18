"""Lab 07: Loop Matrix Multiplication, Symmetric Split, and Gauss Elimination.

Run from the repository root:
    python -m Module2_Mathematical_Physics_I.Lab07_Matrix_Operations_Gauss_Elimination.lab07_starter
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure
from src.seeding import get_lab_params

REGISTRATION_NUMBER = "24PHY0000"


def worked_example_spring_equilibrium(output_path=None) -> None:
    """Solve a 3-mass coupled spring static equilibrium K x = f and plot it."""
    k1, k2, k3, k4 = 20.0, 30.0, 25.0, 15.0
    stiffness = np.array([
        [k1 + k2, -k2, 0.0],
        [-k2, k2 + k3, -k3],
        [0.0, -k3, k3 + k4],
    ])
    forces = np.array([10.0, 15.0, 25.0])
    displacements = np.linalg.solve(stiffness, forces)
    print("Worked spring displacements (m):", np.round(displacements, 4))

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.0))
    im = axes[0].imshow(stiffness, cmap="coolwarm")
    fig.colorbar(im, ax=axes[0], label="Stiffness (N/m)")
    axes[0].set_title("Stiffness Matrix K")
    axes[0].set_xticks([0, 1, 2])
    axes[0].set_yticks([0, 1, 2])

    axes[1].bar(["Mass 1", "Mass 2", "Mass 3"], displacements, color="steelblue")
    axes[1].set_ylabel("Equilibrium Displacement (m)")
    axes[1].set_title("Static Equilibrium Solution x = K^-1 f")
    axes[1].grid(True, axis="y", alpha=0.35)

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab07", "lab07_worked_linear_system.png")


def matmul_loops(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Multiply matrices A (m x n) and B (n x p) using nested loops (without @ or np.dot)."""
    # TODO: Validate A.shape[1] == B.shape[0] and compute C[i, j] = sum_k A[i, k] * B[k, j].
    raise NotImplementedError("Implement matmul_loops")


def symmetric_skew_split(A: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Decompose square matrix A into symmetric S and skew-symmetric K such that A = S + K."""
    # TODO: Verify square matrix, return 0.5*(A + A.T), 0.5*(A - A.T).
    raise NotImplementedError("Implement symmetric_skew_split")


def gauss_elimination_solve(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Solve linear system A x = b using Gaussian elimination with partial pivoting."""
    # TODO: Copy A, b as float arrays; pivot rows on max |M[k:, col]|; eliminate and back-substitute.
    raise NotImplementedError("Implement gauss_elimination_solve")


def main() -> None:
    params = get_lab_params(REGISTRATION_NUMBER, "LAB07")
    worked_example_spring_equilibrium()

    def check_matmul() -> None:
        a = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
        b = np.array([[7, 8], [9, 10], [11, 12]], dtype=float)
        assert_allclose(matmul_loops(a, b), a @ b, label="matmul_loops")

    def check_split() -> None:
        mat = np.array([[3.0, 5.0], [1.0, -1.0]])
        sym, skew = symmetric_skew_split(mat)
        assert_allclose(sym, sym.T, label="symmetric")
        assert_allclose(skew, -skew.T, label="skew-symmetric")
        assert_allclose(sym + skew, mat, label="reconstruction")

    def check_gauss() -> None:
        a = np.array([[1.0, 1.0, 1.0], [2.0, -3.0, 4.0], [3.0, 4.0, 5.0]])
        b = np.array(params["rhs"], dtype=float)
        x = gauss_elimination_solve(a, b)
        assert_allclose(x, np.linalg.solve(a, b), label="gauss_elimination_solve")

    run_task("Task 1: matmul_loops", check_matmul)
    run_task("Task 2: symmetric_skew_split", check_split)
    run_task("Task 3: gauss_elimination_solve", check_gauss)


if __name__ == "__main__":
    main()
