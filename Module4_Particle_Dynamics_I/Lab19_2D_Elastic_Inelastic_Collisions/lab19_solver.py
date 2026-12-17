"""Lab 19: 2D Oblique Collisions and Center-of-Mass Frame."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_2d_momentum(output_path=None) -> None:
    """Plot momentum vector balance for an oblique 2D scattering event."""
    m1, v1, th1 = 4.0, 2.8, math.radians(32.0)
    m2, v2, th2 = 6.1, 1.5, math.radians(-41.0)
    p1f = np.array([m1 * v1 * math.cos(th1), m1 * v1 * math.sin(th1)])
    p2f = np.array([m2 * v2 * math.cos(th2), m2 * v2 * math.sin(th2)])
    p_init = p1f + p2f
    print(f"Worked initial momentum: px={p_init[0]:.2f}, py={p_init[1]:.2f} kg*m/s")

    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    ax.quiver(0, 0, p_init[0], p_init[1], angles="xy", scale_units="xy", scale=1, color="black", label="p_initial")
    ax.quiver(0, 0, p1f[0], p1f[1], angles="xy", scale_units="xy", scale=1, color="navy", label="p1_final")
    ax.quiver(p1f[0], p1f[1], p2f[0], p2f[1], angles="xy", scale_units="xy", scale=1, color="crimson", label="p2_final")
    ax.set_xlim(-1.0, p_init[0] + 2.5)
    ax.set_ylim(-2.0, p1f[1] + 2.5)
    ax.set_xlabel("px (kg m/s)")
    ax.set_ylabel("py (kg m/s)")
    ax.set_title("Lab 19: 2D Momentum Vector Conservation (p_i = p1_f + p2_f)")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.35)
    ax.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab19", "lab19_worked_2d_scattering.png")


def reconstruct_initial_velocity_2d(
    m1: float, v1: float, theta1_deg: float, m2: float, v2: float, theta2_deg: float
) -> tuple[float, float]:
    """Reconstruct pre-collision (speed, angle_deg) of m1 hitting stationary m2.

    Angles are measured counter-clockwise from +x (East): e.g., North of East is +deg,
    South of East is -deg.
    """
    # TODO: Sum x and y momenta of m1 and m2, divide by m1 to get u1_vec, return (norm, atan2_deg).
    raise NotImplementedError("Implement reconstruct_initial_velocity_2d")


def verify_2d_momentum_and_energy(
    m1: float, u1_vec: np.ndarray, m2: float, u2_vec: np.ndarray, v1_vec: np.ndarray, v2_vec: np.ndarray
) -> tuple[float, float]:
    """Return (||p_final - p_initial||, K_initial - K_final)."""
    # TODO: Compute initial/final total momentum vectors and scalar kinetic energies.
    raise NotImplementedError("Implement verify_2d_momentum_and_energy")


def elastic_2d_disk_collision(
    m1: float, m2: float, v1_vec: np.ndarray, v2_vec: np.ndarray, normal_vec: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Compute post-collision velocities for two 2D disks along unit collision normal."""
    # TODO: Normalize normal_vec, decompose relative velocity along normal, apply 1D elastic update along normal.
    raise NotImplementedError("Implement elastic_2d_disk_collision")


def main() -> None:
    worked_example_2d_momentum()

    def check_reconstruct() -> None:
        # Example: m1 = 4.0 kg @ 2.8 m/s (+32 deg), m2 = 6.1 kg @ 1.5 m/s (-41 deg)
        speed, ang = reconstruct_initial_velocity_2d(4.0, 2.8, 32.0, 6.1, 1.5, -41.0)
        assert speed > 0.0
        assert -10.0 < ang < 10.0

    def check_verify() -> None:
        p_err, dke = verify_2d_momentum_and_energy(
            1.0, np.array([2.0, 0.0]), 1.0, np.array([0.0, 0.0]),
            np.array([1.0, 1.0]), np.array([1.0, -1.0]),
        )
        assert_allclose([p_err, dke], [0.0, 0.0], atol=1e-8, label="90-deg equal-mass split")

    def check_disk() -> None:
        v1f, v2f = elastic_2d_disk_collision(
            1.0, 1.0, np.array([2.0, 1.0]), np.array([0.0, 0.0]), np.array([1.0, 0.0])
        )
        assert_allclose(v1f, [0.0, 1.0], label="v1f normal exchange")
        assert_allclose(v2f, [2.0, 0.0], label="v2f normal exchange")

    run_task("Task 1: reconstruct_initial_velocity_2d", check_reconstruct)
    run_task("Task 2: verify_2d_momentum_and_energy", check_verify)
    run_task("Task 3: elastic_2d_disk_collision", check_disk)


if __name__ == "__main__":
    main()
