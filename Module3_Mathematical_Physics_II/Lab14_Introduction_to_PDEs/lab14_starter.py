"""Lab 14: Introduction to Partial Differential Equations (1D Heat and 2D Laplace).

Run from the repository root:
    python -m Module3_Mathematical_Physics_II.Lab14_Introduction_to_PDEs.lab14_starter
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_heat_snapshots(output_path=None) -> None:
    """Solve 1D heat equation u_t = alpha * u_xx and plot snapshots over time."""
    nx, length, alpha, dt = 41, 1.0, 0.1, 0.001
    dx = length / (nx - 1)
    r = alpha * dt / (dx**2)
    print(f"Worked 1D heat CFL parameter r = {r:.4f} (stable <= 0.5)")

    x = np.linspace(0.0, length, nx)
    u = np.sin(np.pi * x / length)
    snapshots = {0: u.copy()}
    for step in range(1, 501):
        u_next = u.copy()
        u_next[1:-1] = u[1:-1] + r * (u[2:] - 2.0 * u[1:-1] + u[:-2])
        u = u_next
        if step in {100, 250, 500}:
            snapshots[step] = u.copy()

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for step, profile in snapshots.items():
        ax.plot(x, profile, linewidth=2, label=f"t = {step * dt:.2f} s")
    ax.set_xlabel("Position x (m)")
    ax.set_ylabel("Temperature u(x, t)")
    ax.set_title("Lab 14: 1D Heat Diffusion Snapshots")
    ax.grid(True, alpha=0.35)
    ax.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab14", "lab14_worked_heat.png")


def heat_1d_explicit(
    nx: int = 41, nt: int = 200, alpha: float = 0.1, length: float = 1.0, dt: float = 0.001
) -> tuple[np.ndarray, np.ndarray]:
    """Solve 1D heat equation u_t = alpha * u_xx with Dirichlet zero BCs and u(x,0)=sin(pi*x/L)."""
    # TODO: Compute dx = length/(nx-1), r = alpha*dt/dx^2 (raise ValueError if r > 0.5),
    # initialize u = np.sin(np.pi * x / length), enforce u[0]=u[-1]=0, and step nt times.
    raise NotImplementedError("Implement heat_1d_explicit")


def laplace_2d_jacobi(nx: int = 25, ny: int = 25, tol: float = 1e-5, max_iter: int = 5000) -> np.ndarray:
    """Solve 2D Laplace equation on [0,1]x[0,1] with top boundary V=100 and other 3 sides V=0."""
    # TODO: Initialize V = np.zeros((ny, nx)), set V[-1, :] = 100.0, iterate Jacobi average until max|dV| < tol.
    raise NotImplementedError("Implement laplace_2d_jacobi")


def main() -> None:
    worked_example_heat_snapshots()

    def check_heat() -> None:
        x, u = heat_1d_explicit(nx=41, nt=200, alpha=0.1, length=1.0, dt=0.001)
        t_final = 200 * 0.001
        exact = np.exp(-0.1 * (np.pi**2) * t_final) * np.sin(np.pi * x)
        assert_allclose(u, exact, atol=5e-3, label="heat_1d_explicit")

    def check_laplace() -> None:
        potential = laplace_2d_jacobi(nx=25, ny=25, tol=1e-5)
        assert 0.0 <= float(potential[12, 12]) <= 100.0
        assert_allclose(potential[-1, 12], 100.0, label="top boundary V=100")

    run_task("Task 1: heat_1d_explicit", check_heat)
    run_task("Task 2: laplace_2d_jacobi", check_laplace)


if __name__ == "__main__":
    main()
