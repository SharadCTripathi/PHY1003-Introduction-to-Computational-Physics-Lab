"""Lab 05: Vector Representation, Algebra, and Coplanarity.

Run from the repository root:
    python -m Module2_Mathematical_Physics_I.Lab05_Vector_Representation_Operations.lab05_starter
"""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure
from src.seeding import get_lab_params

REGISTRATION_NUMBER = "24PHY0000"


def worked_example_vectors_and_kinematics(vec_a: list[float], vec_b: list[float], output_path=None) -> None:
    """Plot 3D vector addition and parametric helical trajectory speed."""
    resultant = [vec_a[i] + vec_b[i] for i in range(3)]

    fig = plt.figure(figsize=(10.5, 4.3))
    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    for vec, col, lbl in [(vec_a, "navy", "A"), (vec_b, "teal", "B"), (resultant, "crimson", "A + B")]:
        ax1.quiver(0, 0, 0, vec[0], vec[1], vec[2], color=col, label=lbl, arrow_length_ratio=0.12)
    lim = max(abs(x) for v in (vec_a, vec_b, resultant) for x in v) + 1
    ax1.set_xlim(-lim, lim)
    ax1.set_ylim(-lim, lim)
    ax1.set_zlim(-lim, lim)
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.set_zlabel("z")
    ax1.set_title("3D Vector Resultant")
    ax1.legend()

    t = np.linspace(0.0, 2.0 * np.pi, 150)
    r_xyz = np.vstack([4.0 * np.cos(t), 4.0 * np.sin(t), 6.0 * t])
    vel = np.gradient(r_xyz, t, axis=1)
    speed = np.linalg.norm(vel, axis=0)

    ax2 = fig.add_subplot(1, 2, 2)
    ax2.plot(t, speed, color="darkorange", linewidth=2, label="Speed |v(t)|")
    ax2.axhline(math.sqrt(16.0 + 36.0), color="black", linestyle="--", label="Exact sqrt(52)")
    ax2.set_xlabel("Time t (s)")
    ax2.set_ylabel("Speed (m/s)")
    ax2.set_title("Helical Motion Speed Verification")
    ax2.set_ylim(6.0, 8.5)
    ax2.grid(True, alpha=0.35)
    ax2.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab05", "lab05_worked_vectors.png")


def dot_product_scratch(a: list[float], b: list[float]) -> float:
    """Compute scalar product a . b using a loop (without np.dot)."""
    # TODO: Validate equal lengths and sum a[i] * b[i].
    raise NotImplementedError("Implement dot_product_scratch")


def angle_between_deg(a: list[float], b: list[float]) -> float:
    """Return angle (in degrees, [0, 180]) between vectors a and b."""
    # TODO: Use dot_product_scratch, clamp cosine to [-1, 1], and convert acos to degrees.
    raise NotImplementedError("Implement angle_between_deg")


def cross_product_scratch(a: list[float], b: list[float]) -> list[float]:
    """Compute 3D cross product a x b without np.cross."""
    # TODO: Return [a1*b2 - a2*b1, a2*b0 - a0*b2, a0*b1 - a1*b0].
    raise NotImplementedError("Implement cross_product_scratch")


def are_coplanar(u: list[float], v: list[float], w: list[float], tol: float = 1e-9) -> bool:
    """Return True iff scalar triple product |u . (v x w)| <= tol."""
    # TODO: Combine dot_product_scratch and cross_product_scratch.
    raise NotImplementedError("Implement are_coplanar")


def main() -> None:
    params = get_lab_params(REGISTRATION_NUMBER, "LAB05")
    vec_a, vec_b = params["vec_a"], params["vec_b"]
    print(f"Student {REGISTRATION_NUMBER} -> A={vec_a}, B={vec_b}")
    worked_example_vectors_and_kinematics(vec_a, vec_b)

    def check_dot_angle() -> None:
        assert_allclose(dot_product_scratch([3, -5, 2], [4, 1, -3]), 1.0, label="dot")
        assert_allclose(angle_between_deg([1, 0, 0], [0, 1, 0]), 90.0, label="angle")

    def check_cross() -> None:
        assert_allclose(cross_product_scratch(vec_a, vec_b), np.cross(vec_a, vec_b), label="cross")

    def check_coplanar() -> None:
        assert are_coplanar([1, 2, 1], [3, 6, 2], [4, 8, 3]) is True
        assert are_coplanar([2, 1, 3], [-1, 3, 2], [1, 1, -2]) is False

    run_task("Task 1: dot_product_scratch and angle_between_deg", check_dot_angle)
    run_task("Task 2: cross_product_scratch", check_cross)
    run_task("Task 3: are_coplanar", check_coplanar)


if __name__ == "__main__":
    main()
