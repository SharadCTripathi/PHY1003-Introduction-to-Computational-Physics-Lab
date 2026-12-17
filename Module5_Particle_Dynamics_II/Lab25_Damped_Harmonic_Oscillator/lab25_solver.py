"""Lab 25: Damped Harmonic Oscillator (Syllabus Hands-On 5)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_damping_regimes(output_path=None) -> None:
    """Plot underdamped, critically damped, and overdamped motion and phase spirals."""
    mass, k, dt, t_max = 1.0, 9.0, 0.01, 6.0
    time_arr = np.arange(0.0, t_max, dt)
    regimes = [
        (0.8, "navy", "Underdamped (b = 0.8)"),
        (6.0, "crimson", "Critically damped (b = 6.0)"),
        (12.0, "teal", "Overdamped (b = 12.0)"),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for b_val, color, label in regimes:
        x, v = 1.0, 0.0
        xs, vs = [], []
        for _ in time_arr:
            xs.append(x)
            vs.append(v)

            def deriv(state_x: float, state_v: float) -> tuple[float, float]:
                return state_v, -(k * state_x + b_val * state_v) / mass

            k1x, k1v = deriv(x, v)
            k2x, k2v = deriv(x + 0.5 * dt * k1x, v + 0.5 * dt * k1v)
            k3x, k3v = deriv(x + 0.5 * dt * k2x, v + 0.5 * dt * k2v)
            k4x, k4v = deriv(x + dt * k3x, v + dt * k3v)
            x += (dt / 6.0) * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
            v += (dt / 6.0) * (k1v + 2.0 * k2v + 2.0 * k3v + k4v)

        axes[0].plot(time_arr, xs, color=color, linewidth=1.8, label=label)
        axes[1].plot(xs, vs, color=color, linewidth=1.8, label=label)

    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Displacement x (m)")
    axes[0].set_title("Damped Oscillator Regimes (m=1, k=9)")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].set_xlabel("Position x (m)")
    axes[1].set_ylabel("Velocity v (m/s)")
    axes[1].set_title("Damped Phase-Space Spirals")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab25", "lab25_worked_damped.png")


def classify_damping_regime(mass: float, k: float, b: float) -> tuple[str, float | None]:
    """Classify m x'' + b x' + k x = 0 and return (regime, damped_period_T_or_None)."""
    # TODO: Compare gamma = b/(2*m) with omega0 = sqrt(k/m).
    # If underdamped: omega_d = sqrt(omega0^2 - gamma^2), return ("underdamped", 2*pi/omega_d).
    raise NotImplementedError("Implement classify_damping_regime")


def simulate_damped_oscillator(
    mass: float, k: float, b: float, x0: float, v0: float = 0.0, dt: float = 0.005, t_max: float = 10.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate m x'' + b x' + k x = 0 using RK4; return (t, x, v)."""
    # TODO: State [x, v], derivative [v, -(k*x + b*v)/mass].
    raise NotImplementedError("Implement simulate_damped_oscillator")


def main() -> None:
    worked_example_damping_regimes()

    def check_regime() -> None:
        # Test system: m = 2 kg, k = 50 N/m, b = 0.5 Ns/m (underdamped)
        regime, td = classify_damping_regime(2.0, 50.0, 0.5)
        assert regime == "underdamped" and td is not None
        assert_allclose(td, 2.0 * math.pi / math.sqrt(25.0 - 0.125**2), label="damped period")
        assert classify_damping_regime(1.0, 4.0, 4.0)[0] == "critically_damped"
        assert classify_damping_regime(1.0, 4.0, 8.0)[0] == "overdamped"

    def check_sim() -> None:
        time_arr, disp, vel = simulate_damped_oscillator(2.0, 50.0, 0.5, 0.2, 0.0, dt=0.005, t_max=10.0)
        assert len(time_arr) == len(disp) == len(vel)
        e0 = 0.5 * 50.0 * 0.2**2
        ef = 0.5 * 2.0 * vel[-1] ** 2 + 0.5 * 50.0 * disp[-1] ** 2
        assert ef < 0.5 * e0

    run_task("Task 1: classify_damping_regime", check_regime)
    run_task("Task 2: simulate_damped_oscillator", check_sim)


if __name__ == "__main__":
    main()
