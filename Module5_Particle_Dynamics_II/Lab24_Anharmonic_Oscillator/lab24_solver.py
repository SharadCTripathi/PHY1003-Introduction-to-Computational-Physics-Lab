"""Lab 24: Anharmonic Oscillator and Nonlinear Pendulum."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_anharmonic(output_path=None) -> None:
    """Compare harmonic vs. Duffing potential and small- vs. large-angle pendulum motion."""
    x_grid = np.linspace(-1.2, 1.2, 200)
    u_harm = 5.0 * (x_grid**2)
    u_duff = 5.0 * (x_grid**2) + 12.5 * (x_grid**4)

    # Large-angle pendulum (140 deg) vs small-angle cosine scaled to 140 deg
    g, length, dt, t_max = 9.81, 1.0, 0.004, 6.0
    time_arr = np.arange(0.0, t_max, dt)
    theta0 = math.radians(140.0)
    th, om = theta0, 0.0
    th_hist = []
    for _ in time_arr:
        th_hist.append(math.degrees(th))
        a_now = -(g / length) * math.sin(th)
        th_next = th + om * dt + 0.5 * a_now * (dt**2)
        a_next = -(g / length) * math.sin(th_next)
        om = om + 0.5 * (a_now + a_next) * dt
        th = th_next

    small_angle_ref = 140.0 * np.cos(math.sqrt(g / length) * time_arr)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(x_grid, u_harm, "--", color="navy", label=r"Harmonic $\frac{1}{2}kx^2$")
    axes[0].plot(x_grid, u_duff, "-", color="crimson", linewidth=2, label=r"Duffing $\frac{1}{2}kx^2 + \frac{1}{4}\beta x^4$")
    axes[0].set_xlabel("x (m)")
    axes[0].set_ylabel("Potential Energy U(x) (J)")
    axes[0].set_title("Harmonic vs. Anharmonic Potential Well")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(time_arr, th_hist, color="crimson", linewidth=2, label="Nonlinear (140 deg)")
    axes[1].plot(time_arr, small_angle_ref, "--", color="gray", label="Linear approx")
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Angle (deg)")
    axes[1].set_title("Breakdown of Isochronism at Large Amplitude")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab24", "lab24_worked_anharmonic.png")


def simulate_nonlinear_pendulum(
    length: float = 1.0, theta0_deg: float = 60.0, dt: float = 0.005, t_max: float = 8.0, g: float = 9.81
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate theta'' = -(g/L)*sin(theta) starting from rest at theta0_deg."""
    # TODO: Use Euler-Cromer or Velocity Verlet; return (t, theta_rad, omega_rad_s).
    raise NotImplementedError("Implement simulate_nonlinear_pendulum")


def simulate_duffing_anharmonic(
    k: float, beta: float, mass: float, x0: float, dt: float = 0.002, t_max: float = 10.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate m x'' = -k x - beta x^3 from rest at x0; return (t, x, v)."""
    # TODO: Use Velocity Verlet for exact symplectic energy conservation in U = 0.5*k*x^2 + 0.25*beta*x^4.
    raise NotImplementedError("Implement simulate_duffing_anharmonic")


def main() -> None:
    worked_example_anharmonic()

    def check_pend() -> None:
        time_arr, theta, omega = simulate_nonlinear_pendulum(1.0, 5.0, dt=0.002, t_max=4.0)
        assert len(time_arr) == len(theta) == len(omega)
        assert_allclose(np.max(np.abs(theta)), math.radians(5.0), rtol=1e-2, label="small-angle amp")

    def check_duffing() -> None:
        time_arr, disp, vel = simulate_duffing_anharmonic(10.0, 50.0, 1.0, 0.5, dt=0.001, t_max=5.0)
        assert len(time_arr) == len(disp) == len(vel)
        e0 = 0.5 * 10.0 * 0.5**2 + 0.25 * 50.0 * 0.5**4
        ef = 0.5 * 1.0 * vel[-1] ** 2 + 0.5 * 10.0 * disp[-1] ** 2 + 0.25 * 50.0 * disp[-1] ** 4
        assert_allclose(ef, e0, rtol=1e-3, label="anharmonic energy conservation")

    run_task("Task 1: simulate_nonlinear_pendulum", check_pend)
    run_task("Task 2: simulate_duffing_anharmonic", check_duffing)


if __name__ == "__main__":
    main()
