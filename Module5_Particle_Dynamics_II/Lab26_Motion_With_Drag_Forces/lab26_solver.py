"""Lab 26: Motion with Linear and Quadratic Drag Forces."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_drag_comparison(output_path=None) -> None:
    """Plot linear-drag terminal velocity and vacuum vs. quadratic-drag projectile arcs."""
    t_lin = np.linspace(0.0, 12.0, 200)
    m, b, g = 1.0, 0.5, 9.81
    v_terminal = m * g / b
    v_lin = v_terminal * (1.0 - np.exp(-(b / m) * t_lin))

    v0, angle, dt = 35.0, 45.0, 0.005
    vx0, vy0 = v0 * math.cos(math.radians(angle)), v0 * math.sin(math.radians(angle))

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(t_lin, v_lin, color="navy", linewidth=2, label="v(t) under F_d = -b v")
    axes[0].axhline(v_terminal, color="crimson", linestyle="--", label=f"Terminal v_T = {v_terminal:.2f} m/s")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Downward Speed (m/s)")
    axes[0].set_title("Approach to Terminal Velocity")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    for c_m, color, label in [(0.0, "navy", "Vacuum (c/m = 0)"), (0.012, "crimson", "Quadratic drag (c/m = 0.012)")]:
        x, y, vx, vy = 0.0, 0.0, vx0, vy0
        xs, ys = [x], [y]
        while y >= 0.0:
            speed = math.hypot(vx, vy)
            ax = -c_m * speed * vx
            ay = -g - c_m * speed * vy
            vx += ax * dt
            vy += ay * dt
            x += vx * dt
            y += vy * dt
            if y >= 0.0:
                xs.append(x)
                ys.append(y)
        axes[1].plot(xs, ys, color=color, linewidth=2, label=label)

    axes[1].set_xlabel("Horizontal Distance x (m)")
    axes[1].set_ylabel("Height y (m)")
    axes[1].set_title("Projectile Trajectory: Vacuum vs. Air Drag")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab26", "lab26_worked_drag.png")


def falling_linear_drag(
    mass: float = 1.0, b: float = 0.5, dt: float = 0.01, t_max: float = 20.0, g: float = 9.81
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Simulate 1D fall from rest under linear air resistance F_drag = -b*v (downward +v)."""
    # TODO: Integrate dv/dt = g - (b/m)*v and dy_drop/dt = v via RK4; return (t, y_drop, v).
    raise NotImplementedError("Implement falling_linear_drag")


def projectile_quadratic_drag(
    v0: float, angle_deg: float, c_over_m: float = 0.01, dt: float = 0.005, g: float = 9.81
) -> tuple[np.ndarray, np.ndarray]:
    """Simulate 2D projectile with drag acceleration -c_over_m * |v| * v_vec until y <= 0."""
    # TODO: Integrate [x, y, vx, vy] until y drops below 0; return (x_arr, y_arr).
    raise NotImplementedError("Implement projectile_quadratic_drag")


def main() -> None:
    worked_example_drag_comparison()

    def check_linear_drag() -> None:
        time_arr, drop_dist, speed = falling_linear_drag(mass=1.0, b=0.5, dt=0.01, t_max=20.0)
        assert len(time_arr) == len(drop_dist) == len(speed)
        v_terminal = 1.0 * 9.81 / 0.5
        assert_allclose(speed[-1], v_terminal, rtol=1e-3, label="terminal velocity")

    def check_quad_drag() -> None:
        x_vac, _ = projectile_quadratic_drag(30.0, 45.0, c_over_m=0.0)
        x_air, _ = projectile_quadratic_drag(30.0, 45.0, c_over_m=0.015)
        assert float(x_air[-1]) < float(x_vac[-1])

    run_task("Task 1: falling_linear_drag", check_linear_drag)
    run_task("Task 2: projectile_quadratic_drag", check_quad_drag)


if __name__ == "__main__":
    main()
