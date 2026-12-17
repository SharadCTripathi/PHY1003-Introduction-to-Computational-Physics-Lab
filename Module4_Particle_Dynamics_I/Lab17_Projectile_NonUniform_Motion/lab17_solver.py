"""Lab 17: Projectile Motion and Target Shooting (Syllabus Hands-On 3)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_projectile_sweep(output_path=None) -> None:
    """Plot projectile trajectories and Range/Max-Height across launch angles 15-75 deg."""
    v0, g = 25.0, 9.81
    angles_deg = [15, 30, 45, 60, 75]

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))
    ranges, heights = [], []
    for deg in angles_deg:
        rad = math.radians(deg)
        t_flight = 2.0 * v0 * math.sin(rad) / g
        t = np.linspace(0.0, t_flight, 150)
        x = v0 * math.cos(rad) * t
        y = v0 * math.sin(rad) * t - 0.5 * g * (t**2)
        axes[0].plot(x, y, linewidth=1.8, label=f"{deg} deg")
        ranges.append(float(x[-1]))
        heights.append(float(np.max(y)))

    axes[0].set_xlabel("Horizontal Distance x (m)")
    axes[0].set_ylabel("Height y (m)")
    axes[0].set_title(f"Projectile Trajectories (v0 = {v0} m/s)")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(angles_deg, ranges, "o-", color="navy", label="Range R (m)")
    axes[1].plot(angles_deg, heights, "s--", color="crimson", label="Max Height H (m)")
    axes[1].set_xlabel("Launch Angle (deg)")
    axes[1].set_ylabel("Distance (m)")
    axes[1].set_title("Range and Max Height vs. Launch Angle")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab17", "lab17_worked_projectiles.png")


def projectile_from_height(
    v0: float, angle_deg: float, h0: float = 0.0, n_pts: int = 200, g: float = 9.81
) -> dict[str, object]:
    """Compute flight time, max height, range, and trajectory arrays (x, y) launched from height h0."""
    # TODO: Solve h0 + v0y*t - 0.5*g*t^2 = 0 for positive root t_flight, then build t, x, y arrays.
    raise NotImplementedError("Implement projectile_from_height")


def angle_for_range_eq_max_height() -> float:
    """Return launch angle (degrees) where horizontal range equals maximum height on level ground."""
    # TODO: R = v0^2 sin(2*theta)/g == H = v0^2 sin^2(theta)/(2g) -> tan(theta) = 4.
    raise NotImplementedError("Implement angle_for_range_eq_max_height")


def solve_launch_speed_for_target(
    target_x: float, target_y: float, angle_deg: float, g: float = 9.81
) -> tuple[float, float]:
    """Return (v0_required, time_to_target) to hit (target_x, target_y) from origin."""
    # TODO: From y = x*tan(theta) - g*x^2/(2*v0^2*cos^2(theta)), solve for v0 and t = target_x/(v0*cos(theta)).
    raise NotImplementedError("Implement solve_launch_speed_for_target")


def main() -> None:
    worked_example_projectile_sweep()

    def check_proj() -> None:
        res = projectile_from_height(20.0, 30.0, h0=5.0)
        assert_allclose(res["y_max"], 5.0 + (10.0**2) / (2 * 9.81), rtol=1e-4, label="y_max")
        assert float(res["t_flight"]) > 2.0

    def check_angle() -> None:
        theta = angle_for_range_eq_max_height()
        assert_allclose(theta, math.degrees(math.atan(4.0)), rtol=1e-6, label="atan(4)")

    def check_target() -> None:
        v0, t_hit = solve_launch_speed_for_target(30.0, 1.8, 35.0)
        y_check = 30.0 * math.tan(math.radians(35.0)) - 0.5 * 9.81 * (t_hit**2)
        assert_allclose(y_check, 1.8, atol=1e-6, label="target hit height")
        assert v0 > 0.0

    run_task("Task 1: projectile_from_height", check_proj)
    run_task("Task 2: angle_for_range_eq_max_height", check_angle)
    run_task("Task 3: solve_launch_speed_for_target", check_target)


if __name__ == "__main__":
    main()
