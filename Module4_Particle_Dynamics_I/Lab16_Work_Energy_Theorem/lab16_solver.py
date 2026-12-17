"""Lab 16: Work-Energy Theorem and Kinetic Friction."""

from __future__ import annotations

from typing import Callable

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_free_fall_energy(output_path=None) -> None:
    """Plot KE, PE, and total mechanical energy vs. height during free fall."""
    mass, h0, g = 2.0, 20.0, 9.81
    height = np.linspace(h0, 0.0, 100)
    pe = mass * g * height
    ke = mass * g * (h0 - height)
    total_e = ke + pe

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.plot(height, pe, linewidth=2, color="navy", label="Potential Energy (PE)")
    ax.plot(height, ke, linewidth=2, color="crimson", label="Kinetic Energy (KE)")
    ax.plot(height, total_e, "--", linewidth=2, color="black", label="Total Energy (KE + PE)")
    ax.set_xlabel("Height h (m)")
    ax.set_ylabel("Energy (J)")
    ax.set_title("Lab 16: Mechanical Energy Conservation in Free Fall")
    ax.grid(True, alpha=0.35)
    ax.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab16", "lab16_worked_energy.png")


def net_work_rough_surface(
    mass: float, force_vec: np.ndarray, disp_vec: np.ndarray, mu_k: float, g: float = 9.81
) -> float:
    """Compute net work done on block pushed on rough horizontal floor (F = [Fx, Fy])."""
    # TODO: Normal N = max(0.0, mass*g - force_vec[1]); f_k = mu_k * N opposing displacement.
    raise NotImplementedError("Implement net_work_rough_surface")


def free_fall_energy_profile(
    mass: float, h0: float, n_pts: int = 100, g: float = 9.81
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return (heights, KE, PE, E_total) from h0 down to 0."""
    # TODO: Compute h = np.linspace(h0, 0, n_pts), PE = m*g*h, KE = m*g*(h0 - h).
    raise NotImplementedError("Implement free_fall_energy_profile")


def line_integral_work(
    force_fn: Callable[[float, float], np.ndarray], path_pts: np.ndarray
) -> float:
    """Evaluate W = sum F_mid . dr along discretized 2D path (N x 2)."""
    # TODO: For each segment i->i+1, compute midpoint force and dot with dr = path[i+1]-path[i].
    raise NotImplementedError("Implement line_integral_work")


def main() -> None:
    worked_example_free_fall_energy()

    def check_rough() -> None:
        work = net_work_rough_surface(10.0, np.array([30.0, 40.0]), np.array([5.0, 0.0]), 0.2, g=9.81)
        assert_allclose(work, 91.9, rtol=1e-3, label="net_work_rough_surface")

    def check_fall() -> None:
        height, ke, pe, tot = free_fall_energy_profile(2.0, 10.0)
        assert_allclose(tot, np.full_like(height, 2.0 * 9.81 * 10.0), label="E_total conservation")
        assert_allclose(ke[0], 0.0, label="initial KE")
        assert_allclose(pe[-1], 0.0, label="final PE")

    def check_line() -> None:
        theta = np.linspace(0.0, 2.0 * np.pi, 400)
        circle = np.column_stack([np.cos(theta), np.sin(theta)])
        w_cons = line_integral_work(lambda x, y: np.array([2.0 * x, 2.0 * y]), circle)
        w_non = line_integral_work(lambda x, y: np.array([-y, x]), circle)
        assert_allclose(w_cons, 0.0, atol=1e-3, label="conservative closed loop")
        assert_allclose(w_non, 2.0 * np.pi, rtol=1e-2, label="vortex closed loop")

    run_task("Task 1: net_work_rough_surface", check_rough)
    run_task("Task 2: free_fall_energy_profile", check_fall)
    run_task("Task 3: line_integral_work", check_line)


if __name__ == "__main__":
    main()
