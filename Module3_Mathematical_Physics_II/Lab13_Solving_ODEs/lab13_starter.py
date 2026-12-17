"""Lab 13: Solving Ordinary Differential Equations (Euler and RK4).

Run from the repository root:
    python -m Module3_Mathematical_Physics_II.Lab13_Solving_ODEs.lab13_starter
"""

from __future__ import annotations

import math
from typing import Callable

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure

OdeRhs = Callable[[float, float], float]


def worked_example_ode_comparison(output_path=None) -> None:
    """Compare exact, Euler (h=0.2), and RK4/solve_ivp solutions for dy/dx = x + y, y(0) = 1."""
    x_exact = np.linspace(0.0, 2.0, 100)
    y_exact = 2.0 * np.exp(x_exact) - x_exact - 1.0

    # Coarse Euler integration (h = 0.2) to illustrate first-order drift
    h_coarse = 0.2
    x_euler = np.arange(0.0, 2.0 + 1e-9, h_coarse)
    y_euler = np.zeros_like(x_euler)
    y_euler[0] = 1.0
    for idx in range(len(x_euler) - 1):
        y_euler[idx + 1] = y_euler[idx] + h_coarse * (x_euler[idx] + y_euler[idx])

    sol_ivp = solve_ivp(lambda x, y: [x + y[0]], (0.0, 2.0), [1.0], t_eval=x_euler)
    print(f"Worked ODE at x=2: exact={y_exact[-1]:.5f}, Euler(h=0.2)={y_euler[-1]:.5f}, RK45={sol_ivp.y[0, -1]:.5f}")

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.plot(x_exact, y_exact, color="black", linewidth=2, label=r"Exact $2e^x - x - 1$")
    ax.plot(x_euler, y_euler, "o--", color="crimson", label="Euler (h = 0.2)")
    ax.plot(x_euler, sol_ivp.y[0], "s", color="teal", markersize=5, label="SciPy RK45")
    ax.set_xlabel("x")
    ax.set_ylabel("y(x)")
    ax.set_title("Lab 13: Initial Value Problem dy/dx = x + y, y(0) = 1")
    ax.grid(True, alpha=0.35)
    ax.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab13", "lab13_worked_ode.png")


def euler_ode(f: OdeRhs, x0: float, y0: float, x_end: float, h: float) -> tuple[np.ndarray, np.ndarray]:
    """Solve dy/dx = f(x, y) from x0 to x_end with step h using Euler's method."""
    # TODO: Build grid of n_steps = round((x_end - x0)/h), update y_{k+1} = y_k + h * f(x_k, y_k).
    raise NotImplementedError("Implement euler_ode")


def rk4_ode(f: OdeRhs, x0: float, y0: float, x_end: float, h: float) -> tuple[np.ndarray, np.ndarray]:
    """Solve dy/dx = f(x, y) using classical 4th-order Runge-Kutta (RK4)."""
    # TODO: Compute k1, k2, k3, k4 and update y_{k+1} = y_k + (h/6)*(k1 + 2*k2 + 2*k3 + k4).
    raise NotImplementedError("Implement rk4_ode")


def main() -> None:
    worked_example_ode_comparison()
    rhs: OdeRhs = lambda x, y: x + y
    exact_at_1 = 2.0 * math.e - 2.0

    def check_euler() -> None:
        x_vals, y_vals = euler_ode(rhs, 0.0, 1.0, 1.0, 0.01)
        assert len(x_vals) == len(y_vals)
        assert_allclose(y_vals[-1], exact_at_1, rtol=2e-2, label="euler y(1)")

    def check_rk4() -> None:
        x_vals, y_vals = rk4_ode(rhs, 0.0, 1.0, 1.0, 0.1)
        assert len(x_vals) == len(y_vals)
        assert_allclose(y_vals[-1], exact_at_1, rtol=1e-5, label="rk4 y(1)")

    run_task("Task 1: euler_ode", check_euler)
    run_task("Task 2: rk4_ode", check_rk4)


if __name__ == "__main__":
    main()
