"""Lab 18: 1D Particle Collisions and Coefficient of Restitution."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_restitution_sweep(output_path=None) -> None:
    """Plot final velocities and kinetic energy loss across restitution e in [0, 1]."""
    m1, m2, u1, u2 = 1.0, 2.0, 6.0, 0.0
    e_vals = np.linspace(0.0, 1.0, 100)
    v1_vals = (m1 * u1 + m2 * u2 - m2 * e_vals * (u1 - u2)) / (m1 + m2)
    v2_vals = (m1 * u1 + m2 * u2 + m1 * e_vals * (u1 - u2)) / (m1 + m2)
    reduced_mass = (m1 * m2) / (m1 + m2)
    delta_ke = 0.5 * reduced_mass * ((u1 - u2) ** 2) * (1.0 - e_vals**2)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(e_vals, v1_vals, linewidth=2, color="navy", label="v1 (1 kg)")
    axes[0].plot(e_vals, v2_vals, linewidth=2, color="crimson", label="v2 (2 kg)")
    axes[0].axhline(0.0, color="gray", linestyle="--")
    axes[0].set_xlabel("Coefficient of Restitution (e)")
    axes[0].set_ylabel("Final Velocity (m/s)")
    axes[0].set_title("Post-Collision Velocities vs. Restitution")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(e_vals, delta_ke, linewidth=2, color="darkorange")
    axes[1].set_xlabel("Coefficient of Restitution (e)")
    axes[1].set_ylabel("Kinetic Energy Loss (J)")
    axes[1].set_title("Dissipated Kinetic Energy vs. Restitution")
    axes[1].grid(True, alpha=0.35)

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab18", "lab18_worked_collisions.png")


def collide_1d(m1: float, m2: float, u1: float, u2: float, e: float = 1.0) -> tuple[float, float, float]:
    """Compute post-collision velocities (v1, v2) and kinetic energy loss delta_ke = K_i - K_f."""
    # TODO: Solve conservation of momentum and v2 - v1 = e * (u1 - u2).
    raise NotImplementedError("Implement collide_1d")


def infer_restitution_from_stop(m1: float, m2: float) -> float:
    """Return coefficient of restitution e if m1 stops dead after hitting stationary m2."""
    # TODO: Show analytically from collide_1d with u2=0, v1=0 that e = m1 / m2.
    raise NotImplementedError("Implement infer_restitution_from_stop")


def simulate_two_blocks_1d(
    m1: float, m2: float, x1_0: float, x2_0: float, u1: float, u2: float, e: float, dt: float, t_max: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Simulate two 1D blocks colliding when x1 >= x2; return (t, x1, x2)."""
    # TODO: Advance positions x1 += v1*dt, x2 += v2*dt; trigger collide_1d once when x1 >= x2 and v1 > v2.
    raise NotImplementedError("Implement simulate_two_blocks_1d")


def main() -> None:
    worked_example_restitution_sweep()

    def check_collide() -> None:
        v1, v2, dke = collide_1d(1.0, 1.0, 4.0, 0.0, e=1.0)
        assert_allclose([v1, v2, dke], [0.0, 4.0, 0.0], atol=1e-8, label="equal mass elastic")
        v1_in, v2_in, dke_in = collide_1d(2.0, 2.0, 6.0, 0.0, e=0.0)
        assert_allclose([v1_in, v2_in, dke_in], [3.0, 3.0, 18.0], atol=1e-8, label="perfectly inelastic")

    def check_restitution() -> None:
        assert_allclose(infer_restitution_from_stop(1.0, 2.0), 0.5, label="restitution")

    def check_sim() -> None:
        t, x1, x2 = simulate_two_blocks_1d(1.0, 3.0, 0.0, 4.0, 5.0, 0.0, 1.0, 0.01, 2.0)
        assert len(t) == len(x1) == len(x2)
        assert x1[-1] < x2[-1]

    run_task("Task 1: collide_1d", check_collide)
    run_task("Task 2: infer_restitution_from_stop", check_restitution)
    run_task("Task 3: simulate_two_blocks_1d", check_sim)


if __name__ == "__main__":
    main()
