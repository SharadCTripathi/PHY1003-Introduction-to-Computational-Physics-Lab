"""Lab 03: Three-Dimensional Data Visualization and Scalar Fields.

Run from the repository root:
    python -m Module1_Basic_Data_Operations.Lab03_3D_Data_Visualization.lab03_starter
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, assert_shape, run_task
from src.plotting import finalize_figure


def worked_example_wave_packet(output_path=None) -> None:
    """Plot a 2D Gaussian wave packet as a 3D surface and filled contour map."""
    axis = np.linspace(-3.0, 3.0, 80)
    X, Y = np.meshgrid(axis, axis)
    Z = np.exp(-(X**2 + Y**2) / 3.0) * np.cos(2.0 * X)

    fig = plt.figure(figsize=(10.5, 4.3))
    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    ax1.plot_surface(X, Y, Z, cmap="viridis", edgecolor="none")
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.set_zlabel("z(x, y)")
    ax1.set_title("3D Wave Packet Surface")

    ax2 = fig.add_subplot(1, 2, 2)
    contour = ax2.contourf(X, Y, Z, levels=20, cmap="viridis")
    fig.colorbar(contour, ax=ax2, label="Amplitude z")
    ax2.set_xlabel("x")
    ax2.set_ylabel("y")
    ax2.set_title("2D Filled Contour Map")
    ax2.set_aspect("equal")

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab03", "lab03_worked_wave_packet.png")


def evaluate_paraboloid_surface(
    x_vals: np.ndarray, y_vals: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Create meshgrid (X, Y) and compute Z = X^2 + Y^2."""
    # TODO: Use np.meshgrid and return X, Y, Z.
    raise NotImplementedError("Implement evaluate_paraboloid_surface")


def plot_surface_and_contour(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> Path:
    """Create a 1x2 figure with a 3D surface plot and a 2D filled contour plot."""
    # TODO: Plot 3D surface in subplot 1, contourf + colorbar in subplot 2, and save via finalize_figure.
    raise NotImplementedError("Implement plot_surface_and_contour")


def unit_normal_to_paraboloid(x0: float, y0: float) -> np.ndarray:
    """Return unit normal vector to f(x, y, z) = x^2 + y^2 - z = 0 at (x0, y0, x0^2+y0^2)."""
    # TODO: Compute grad(f) = [2*x0, 2*y0, -1] and normalize by its Euclidean norm.
    raise NotImplementedError("Implement unit_normal_to_paraboloid")


def main() -> None:
    worked_example_wave_packet()
    grid_1d = np.linspace(-3.0, 3.0, 40)

    def check_surface() -> None:
        X, Y, Z = evaluate_paraboloid_surface(grid_1d, grid_1d)
        assert_shape(Z, (40, 40), "Z")
        assert_allclose(Z[0, 0], 18.0, label="corner Z(-3,-3)")
        saved = plot_surface_and_contour(X, Y, Z)
        assert saved.exists()

    def check_normal() -> None:
        n_hat = unit_normal_to_paraboloid(1.0, 2.0)
        expected = np.array([2.0, 4.0, -1.0]) / np.sqrt(21.0)
        assert_allclose(n_hat, expected, label="unit normal at (1, 2, 5)")

    run_task("Task 1 & 2: surface + contour plot", check_surface)
    run_task("Task 3: unit_normal_to_paraboloid", check_normal)


if __name__ == "__main__":
    main()
