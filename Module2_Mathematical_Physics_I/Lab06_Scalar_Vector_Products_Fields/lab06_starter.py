"""Lab 06: Gradient, Divergence, Curl, and Conservative Fields.

Run from the repository root:
    python -m Module2_Mathematical_Physics_I.Lab06_Scalar_Vector_Products_Fields.lab06_starter
"""

from __future__ import annotations

import math
from typing import Callable

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure

ScalarField = Callable[[float, float, float], float]
VectorField = Callable[[float, float, float], tuple[float, float, float]]


def worked_example_quiver_fields(output_path=None) -> None:
    """Visualize a radial source field vs. a rotational vortex field in 2D."""
    axis = np.linspace(-2.0, 2.0, 14)
    X, Y = np.meshgrid(axis, axis)

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2))
    axes[0].quiver(X, Y, X, Y, color="navy")
    axes[0].set_title("Source Field (div > 0, curl = 0)")
    axes[1].quiver(X, Y, -Y, X, color="crimson")
    axes[1].set_title("Vortex Field (div = 0, curl != 0)")
    for ax in axes:
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.25)

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab06", "lab06_worked_fields.png")


def numerical_gradient_3d(phi_fn: ScalarField, x: float, y: float, z: float, h: float = 1e-5) -> np.ndarray:
    """Compute [dphi/dx, dphi/dy, dphi/dz] via central finite differences."""
    # TODO: Evaluate (phi(x+h, y, z) - phi(x-h, y, z)) / (2*h) along each axis.
    raise NotImplementedError("Implement numerical_gradient_3d")


def numerical_divergence(field_fn: VectorField, x: float, y: float, z: float, h: float = 1e-5) -> float:
    """Compute dFx/dx + dFy/dy + dFz/dz via central finite differences."""
    # TODO: Sum the three diagonal partial derivatives.
    raise NotImplementedError("Implement numerical_divergence")


def numerical_curl(field_fn: VectorField, x: float, y: float, z: float, h: float = 1e-5) -> np.ndarray:
    """Compute [dFz/dy - dFy/dz, dFx/dz - dFz/dx, dFy/dx - dFx/dy]."""
    # TODO: Evaluate all six off-diagonal partial derivatives via central difference.
    raise NotImplementedError("Implement numerical_curl")


def classify_vector_field(
    field_fn: VectorField, points: list[tuple[float, float, float]], tol: float = 1e-4
) -> dict[str, object]:
    """Check whether field_fn is solenoidal (div ~ 0) and irrotational (curl ~ 0)."""
    # TODO: Evaluate divergence and curl norm across every point in `points`.
    raise NotImplementedError("Implement classify_vector_field")


def main() -> None:
    worked_example_quiver_fields()
    sample_points = [(0.5, 1.0, -0.5), (1.2, -0.8, 0.7), (-1.0, 0.4, 1.1)]

    def check_grad() -> None:
        phi = lambda x, y, z: 2.0 * x**2 * y * z**3
        grad = numerical_gradient_3d(phi, 1.0, 2.0, 1.0)
        assert_allclose(grad, [8.0, 2.0, 12.0], rtol=1e-5, label="grad(phi)")

    def check_div_curl() -> None:
        conservative_field = lambda x, y, z: (2.0 * x, 2.0 * y, 2.0 * z)
        assert_allclose(numerical_divergence(conservative_field, 1.0, 1.0, 1.0), 6.0, label="div(F)")
        assert_allclose(numerical_curl(conservative_field, 1.0, 1.0, 1.0), [0.0, 0.0, 0.0], atol=1e-6, label="curl(F)")

    def check_classify() -> None:
        irrotational_field = lambda x, y, z: (math.sin(y) + z, x * math.cos(y) - z, x - y)
        classification = classify_vector_field(irrotational_field, sample_points)
        assert classification["is_irrotational"] is True

    run_task("Task 1: numerical_gradient_3d", check_grad)
    run_task("Task 2: numerical_divergence and numerical_curl", check_div_curl)
    run_task("Task 3: classify_vector_field", check_classify)


if __name__ == "__main__":
    main()
