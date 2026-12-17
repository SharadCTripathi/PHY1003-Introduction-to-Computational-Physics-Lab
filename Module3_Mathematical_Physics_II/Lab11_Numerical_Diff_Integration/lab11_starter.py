"""Lab 11: Numerical Differentiation and Integration (Syllabus Hands-On 1).

Run from the repository root:
    python -m Module3_Mathematical_Physics_II.Lab11_Numerical_Diff_Integration.lab11_starter
"""

from __future__ import annotations

import math
from typing import Callable

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure

ScalarFn = Callable[[float], float]


def worked_example_diff_and_quad(output_path=None) -> None:
    """Demonstrate finite-difference error scaling and Simpson integration area."""
    x0 = math.pi / 3.0
    exact_deriv = -math.sin(x0)
    step_sizes = np.logspace(-15, -1, 30)
    fwd_errs = [abs((math.cos(x0 + h) - math.cos(x0)) / h - exact_deriv) for h in step_sizes]
    cen_errs = [abs((math.cos(x0 + h) - math.cos(x0 - h)) / (2.0 * h) - exact_deriv) for h in step_sizes]

    x_int = np.linspace(0.0, 1.0, 100)
    y_int = (x_int**2) / (1.0 + x_int**3)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].loglog(step_sizes, fwd_errs, "o-", label="Forward O(h)")
    axes[0].loglog(step_sizes, cen_errs, "s-", label="Central O(h^2)")
    axes[0].set_xlabel("Step size h")
    axes[0].set_ylabel("Absolute Derivative Error")
    axes[0].set_title("Truncation vs. Round-Off Trade-off")
    axes[0].grid(True, which="both", alpha=0.35)
    axes[0].legend()

    axes[1].plot(x_int, y_int, color="navy", linewidth=2, label=r"$f(x) = x^2 / (1 + x^3)$")
    axes[1].fill_between(x_int, 0.0, y_int, color="skyblue", alpha=0.45, label=f"Exact area = {math.log(2)/3:.4f}")
    axes[1].set_xlabel("x")
    axes[1].set_ylabel("f(x)")
    axes[1].set_title("Definite Integral Over [0, 1]")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab11", "lab11_worked_diff_int.png")


def diff_forward(f: ScalarFn, x: float, h: float) -> float:
    """Compute (f(x + h) - f(x)) / h."""
    # TODO: Implement forward difference formula.
    raise NotImplementedError("Implement diff_forward")


def diff_backward(f: ScalarFn, x: float, h: float) -> float:
    """Compute (f(x) - f(x - h)) / h."""
    # TODO: Implement backward difference formula.
    raise NotImplementedError("Implement diff_backward")


def diff_central(f: ScalarFn, x: float, h: float) -> float:
    """Compute (f(x + h) - f(x - h)) / (2 * h)."""
    # TODO: Implement central difference formula.
    raise NotImplementedError("Implement diff_central")


def trapezoidal_rule(f: ScalarFn, a: float, b: float, n: int) -> float:
    """Integrate f over [a, b] using composite trapezoidal rule with n subintervals."""
    # TODO: Check n >= 1, h = (b - a)/n, accumulate endpoints/2 + interior points.
    raise NotImplementedError("Implement trapezoidal_rule")


def simpson_one_third(f: ScalarFn, a: float, b: float, n: int) -> float:
    """Integrate f over [a, b] using composite Simpson's 1/3 rule (requires even n >= 2)."""
    # TODO: Raise ValueError if n % 2 != 0 or n < 2; apply weights 1, 4, 2, ..., 4, 1.
    raise NotImplementedError("Implement simpson_one_third")


def main() -> None:
    worked_example_diff_and_quad()

    def check_diff() -> None:
        x0 = math.pi / 3.0
        exact = -math.sin(x0)
        assert_allclose(diff_forward(math.cos, x0, 1e-4), exact, rtol=1e-3, label="forward")
        assert_allclose(diff_backward(math.cos, x0, 1e-4), exact, rtol=1e-3, label="backward")
        assert_allclose(diff_central(math.cos, x0, 1e-4), exact, rtol=1e-7, label="central")

    def check_quad() -> None:
        integrand = lambda x: x**2 / (1.0 + x**3)
        exact = math.log(2.0) / 3.0
        trap_val = trapezoidal_rule(integrand, 0.0, 1.0, 20)
        simp_val = simpson_one_third(integrand, 0.0, 1.0, 20)
        assert_allclose(trap_val, exact, rtol=1e-2, label="trapezoidal")
        assert_allclose(simp_val, exact, rtol=1e-5, label="simpson_1_3")

    run_task("Task 1: finite differences", check_diff)
    run_task("Task 2: trapezoidal_rule and simpson_one_third", check_quad)


if __name__ == "__main__":
    main()
