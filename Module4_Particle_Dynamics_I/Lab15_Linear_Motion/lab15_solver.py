"""Lab 15: 1D Linear Motion and Bouncing Ball Simulation."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_bouncing_ball(output_path=None) -> None:
    """Compare elastic (e=1.0) vs. inelastic (e=0.8) bouncing ball motion from 19.6 m."""
    dt, t_max, g = 0.005, 6.5, 9.8
    time_arr = np.arange(0.0, t_max, dt)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for e_val, color, label in [(1.0, "navy", "Elastic (e = 1.0)"), (0.8, "crimson", "Inelastic (e = 0.8)")]:
        y, v = 19.6, 0.0
        y_hist, v_hist = [], []
        for _ in time_arr:
            y_hist.append(y)
            v_hist.append(v)
            v -= g * dt
            y += v * dt
            if y < 0.0:
                y = 0.0
                v = -e_val * v
        axes[0].plot(time_arr, y_hist, color=color, label=label)
        axes[1].plot(time_arr, v_hist, color=color, alpha=0.85, label=label)

    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Height y (m)")
    axes[0].set_title("Bouncing Ball Height vs. Time")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Velocity v (m/s)")
    axes[1].set_title("Bouncing Ball Velocity vs. Time")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab15", "lab15_worked_bouncing_ball.png")


def estimate_runway_kinematics(v_knots: float, time_s: float) -> tuple[float, float]:
    """Convert v_knots (1 knot = 0.514444 m/s) and return (accel_m_s2, min_runway_m)."""
    # TODO: v = v_knots * 0.514444; a = v / time_s; s = 0.5 * a * time_s**2.
    raise NotImplementedError("Implement estimate_runway_kinematics")


def integrate_velocity_sensor_data(t_arr: np.ndarray, v_arr: np.ndarray) -> float:
    """Estimate distance travelled from discrete velocity sensor samples (trapezoidal)."""
    # TODO: Use np.trapezoid (or manual loop sum of 0.5*(v[i]+v[i+1])*(t[i+1]-t[i])).
    raise NotImplementedError("Implement integrate_velocity_sensor_data")


def simulate_bouncing_ball(
    h0: float = 19.6, restitution: float = 1.0, dt: float = 0.005, t_max: float = 6.0, g: float = 9.8
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Simulate vertical bouncing ball with floor impact at y = 0; return (t, y, v)."""
    # TODO: Step y and v with Euler-Cromer; if y < 0, clamp y = 0 and set v = -restitution * v.
    raise NotImplementedError("Implement simulate_bouncing_ball")


def main() -> None:
    worked_example_bouncing_ball()

    def check_runway() -> None:
        accel, runway = estimate_runway_kinematics(180.0, 30.0)
        assert_allclose(accel, 180.0 * 0.514444 / 30.0, rtol=1e-4, label="runway accel")
        assert runway > 1300.0

    def check_sensor() -> None:
        t = np.array([0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0])
        v = np.array([0.0, 10.0, 18.0, 25.0, 29.0, 32.0, 20.0, 11.0])
        dist = integrate_velocity_sensor_data(t, v)
        assert_allclose(dist, 279.0, rtol=1e-4, label="sensor distance")

    def check_bounce() -> None:
        t, y, v = simulate_bouncing_ball(h0=19.6, restitution=1.0, dt=0.002, t_max=4.2)
        assert len(t) == len(y) == len(v)
        assert float(np.min(y)) >= 0.0

    run_task("Task 1: estimate_runway_kinematics", check_runway)
    run_task("Task 2: integrate_velocity_sensor_data", check_sensor)
    run_task("Task 3: simulate_bouncing_ball", check_bounce)


if __name__ == "__main__":
    main()
