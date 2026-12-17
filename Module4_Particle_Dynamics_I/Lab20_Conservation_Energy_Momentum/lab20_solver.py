"""Lab 20: Conservation of Energy and Angular Momentum."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_central_orbit(output_path=None) -> None:
    """Integrate F = -k r^3 r_hat using Velocity Verlet and plot orbit + conserved Lz/E."""
    k, mass, dt, n_steps = 1.0, 1.0, 0.004, 2500
    r = np.array([1.2, 0.0])
    v = np.array([0.0, 1.1])
    pos = np.zeros((n_steps, 2))
    lz_vals = np.zeros(n_steps)
    e_vals = np.zeros(n_steps)

    def accel(r_vec: np.ndarray) -> np.ndarray:
        return -(k / mass) * float(np.dot(r_vec, r_vec)) * r_vec

    a = accel(r)
    for step in range(n_steps):
        pos[step] = r
        lz_vals[step] = mass * (r[0] * v[1] - r[1] * v[0])
        r2 = float(np.dot(r, r))
        e_vals[step] = 0.5 * mass * float(np.dot(v, v)) + 0.25 * k * (r2**2)
        r = r + v * dt + 0.5 * a * (dt**2)
        a_next = accel(r)
        v = v + 0.5 * (a + a_next) * dt
        a = a_next

    time_arr = np.arange(n_steps) * dt
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    axes[0].plot(pos[:, 0], pos[:, 1], color="navy", linewidth=1.2)
    axes[0].scatter([0.0], [0.0], color="crimson", label="Force center")
    axes[0].set_xlabel("x (m)")
    axes[0].set_ylabel("y (m)")
    axes[0].set_title(r"Precessing Orbit Under $F = -k r^3 \hat{r}$")
    axes[0].set_aspect("equal")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(time_arr, lz_vals, label="Angular momentum Lz", color="teal")
    axes[1].plot(time_arr, e_vals, "--", label="Total energy E", color="darkorange")
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Conserved Quantity")
    axes[1].set_title("Conservation of Lz and E (Velocity Verlet)")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab20", "lab20_worked_orbit.png")


def pendulum_block_collision(m1: float, m2: float, length_m: float, g: float = 9.81) -> tuple[float, float]:
    """Ball m1 released horizontally from cord length_m strikes stationary m2 elastically.

    Returns (v1_after, v2_after) immediately after impact.
    """
    # TODO: Compute impact speed u1 = sqrt(2*g*length_m), then apply 1D elastic collision formulas.
    raise NotImplementedError("Implement pendulum_block_collision")


def central_force_orbit(
    k: float,
    mass: float,
    r0_vec: np.ndarray,
    v0_vec: np.ndarray,
    dt: float = 0.002,
    n_steps: int = 2000,
) -> dict[str, np.ndarray]:
    """Integrate 2D orbit under F = -k * r^3 * r_hat = -k * r^2 * r_vec using Velocity Verlet."""
    # TODO: Track pos (N,2), vel (N,2), angular momentum Lz = m*(x*vy - y*vx), and total energy E.
    raise NotImplementedError("Implement central_force_orbit")


def main() -> None:
    worked_example_central_orbit()

    def check_pendulum_hit() -> None:
        # Example: 1.0 kg ball on a 27-inch (0.6858 m) cord hits a 5.0 kg block
        v1, v2 = pendulum_block_collision(1.0, 5.0, 27.0 * 0.0254)
        u1 = math.sqrt(2.0 * 9.81 * 27.0 * 0.0254)
        assert_allclose(v1, ((1.0 - 5.0) / 6.0) * u1, label="ball rebound")
        assert_allclose(v2, (2.0 / 6.0) * u1, label="block speed")

    def check_orbit() -> None:
        res = central_force_orbit(
            k=1.0, mass=1.0, r0_vec=np.array([1.2, 0.0]), v0_vec=np.array([0.0, 1.1]), dt=0.002, n_steps=1500
        )
        lz = res["Lz"]
        etot = res["E"]
        assert_allclose(lz, np.full_like(lz, lz[0]), rtol=1e-6, label="angular momentum Lz")
        assert_allclose(etot, np.full_like(etot, etot[0]), rtol=1e-4, label="total energy E")

    run_task("Task 1: pendulum_block_collision", check_pendulum_hit)
    run_task("Task 2: central_force_orbit", check_orbit)


if __name__ == "__main__":
    main()
