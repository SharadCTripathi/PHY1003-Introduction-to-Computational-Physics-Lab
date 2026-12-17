"""Lab 21: Simple Harmonic Motion and Integrator Stability (Syllabus Hands-On 4)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_shm_and_stability(output_path=None) -> None:
    """Plot SHM kinematics and compare Forward Euler vs. Euler-Cromer energy stability."""
    omega, x0, v0, dt, t_max = 4.0, 0.1, 0.0, 0.025, 12.0
    time_arr = np.arange(0.0, t_max, dt)
    e0 = 0.5 * (omega**2) * (x0**2)

    xe, ve = np.zeros_like(time_arr), np.zeros_like(time_arr)
    xc, vc = np.zeros_like(time_arr), np.zeros_like(time_arr)
    xe[0], ve[0] = x0, v0
    xc[0], vc[0] = x0, v0
    for i in range(len(time_arr) - 1):
        # Forward Euler uses old velocity
        xe[i + 1] = xe[i] + ve[i] * dt
        ve[i + 1] = ve[i] - (omega**2) * xe[i] * dt
        # Symplectic Euler-Cromer updates velocity first
        vc[i + 1] = vc[i] - (omega**2) * xc[i] * dt
        xc[i + 1] = xc[i] + vc[i + 1] * dt

    energy_euler = 0.5 * (ve**2 + (omega * xe) ** 2) / e0
    energy_cromer = 0.5 * (vc**2 + (omega * xc) ** 2) / e0

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(time_arr, xe, "--", color="crimson", label="Forward Euler")
    axes[0].plot(time_arr, xc, "-", color="navy", label="Euler-Cromer")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Displacement x (m)")
    axes[0].set_title("SHM Trajectory: Euler Instability vs. Euler-Cromer")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(time_arr, energy_euler, "--", color="crimson", label="Forward Euler E / E0")
    axes[1].plot(time_arr, energy_cromer, "-", color="teal", label="Euler-Cromer E / E0")
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Normalized Energy E / E0")
    axes[1].set_title("Energy Conservation Comparison")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab21", "lab21_worked_shm.png")


def shm_analytic(
    mass: float, k: float, x0: float, v0: float, t: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return analytical (x, v, a) arrays for a spring-mass SHM oscillator."""
    # TODO: omega = sqrt(k/m), x = x0*cos(w*t) + (v0/w)*sin(w*t), compute v and a = -w^2 * x.
    raise NotImplementedError("Implement shm_analytic")


def parallel_springs_summary(mass: float, k1: float, k2: float, x0: float, t_eval: float) -> tuple[float, float, float]:
    """Return (omega, period_T, x_at_t_eval) for parallel springs starting from rest at x0."""
    # TODO: k_eff = k1 + k2; compute omega, T = 2*pi/omega, and x0*cos(omega*t_eval).
    raise NotImplementedError("Implement parallel_springs_summary")


def shm_euler_and_cromer(
    omega: float, x0: float, v0: float, dt: float, t_max: float, method: str = "cromer"
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate x'' = -omega^2 * x using 'euler' or symplectic 'cromer'; return (t, x, v)."""
    # TODO: For 'euler' use old v to update x; for 'cromer' update v first, then x += v_new * dt.
    raise NotImplementedError("Implement shm_euler_and_cromer")


def main() -> None:
    worked_example_shm_and_stability()

    def check_analytic() -> None:
        time_arr = np.linspace(0.0, 2.0, 100)
        disp, vel, acc = shm_analytic(0.35, 130.0, 0.1, 0.0, time_arr)
        assert len(disp) == len(vel) == len(acc)
        assert_allclose(acc, -(130.0 / 0.35) * disp, label="a == -w^2 x")

    def check_parallel() -> None:
        w, period, xt = parallel_springs_summary(2.0, 100.0, 200.0, 0.1, 0.5)
        w_ref = math.sqrt(300.0 / 2.0)
        assert_allclose([w, period, xt], [w_ref, 2.0 * math.pi / w_ref, 0.1 * math.cos(w_ref * 0.5)], label="parallel")

    def check_symplectic() -> None:
        w = 5.0
        _, x_e, v_e = shm_euler_and_cromer(w, 0.1, 0.0, 0.02, 20.0, method="euler")
        _, x_c, v_c = shm_euler_and_cromer(w, 0.1, 0.0, 0.02, 20.0, method="cromer")
        e0 = 0.5 * (w**2) * (0.1**2)
        drift_e = abs(0.5 * (v_e[-1] ** 2 + (w * x_e[-1]) ** 2) - e0) / e0
        drift_c = abs(0.5 * (v_c[-1] ** 2 + (w * x_c[-1]) ** 2) - e0) / e0
        assert drift_c < 0.05 and drift_e > drift_c

    run_task("Task 1: shm_analytic", check_analytic)
    run_task("Task 1b: parallel_springs_summary", check_parallel)
    run_task("Task 2 & 3: Euler vs. Euler-Cromer", check_symplectic)


if __name__ == "__main__":
    main()
