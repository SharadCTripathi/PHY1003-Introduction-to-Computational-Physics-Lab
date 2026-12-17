"""Lab 12: Root Finding Methods for Non-Linear Equations (CO3).

Run from the repository root:
    python -m Module3_Mathematical_Physics_II.Lab12_Root_Finding_Methods.lab12_starter
"""

from __future__ import annotations

import math
from typing import Callable

import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure

ScalarFn = Callable[[float], float]


def worked_example_roots(output_path=None) -> None:
    """Plot f(x) = cos(x) - x and compare Bisection vs. Newton convergence."""
    root_cos = optimize.brentq(lambda x: math.cos(x) - x, 0.0, 1.0)
    print(f"Worked root of cos(x) - x = 0: {root_cos:.10f}")

    # Track Bisection vs Newton error on f(x) = cos(x) - x
    a, b = 0.0, 1.0
    bisect_errs = []
    for _ in range(15):
        mid = 0.5 * (a + b)
        bisect_errs.append(max(abs(mid - root_cos), 1e-16))
        if (math.cos(a) - a) * (math.cos(mid) - mid) <= 0.0:
            b = mid
        else:
            a = mid

    xn = 0.5
    newton_errs = []
    for _ in range(6):
        newton_errs.append(max(abs(xn - root_cos), 1e-16))
        xn = xn - (math.cos(xn) - xn) / (-math.sin(xn) - 1.0)

    x_grid = np.linspace(-0.2, 1.4, 200)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(x_grid, np.cos(x_grid) - x_grid, color="navy", linewidth=2, label=r"$f(x)=\cos(x)-x$")
    axes[0].axhline(0.0, color="gray", linestyle="--")
    axes[0].scatter([root_cos], [0.0], color="crimson", zorder=5, label=f"Root = {root_cos:.4f}")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("f(x)")
    axes[0].set_title("Root Crossing of f(x) = cos(x) - x")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].semilogy(range(1, len(bisect_errs) + 1), bisect_errs, "o-", label="Bisection (linear)")
    axes[1].semilogy(range(1, len(newton_errs) + 1), newton_errs, "s-", color="crimson", label="Newton-Raphson (quadratic)")
    axes[1].set_xlabel("Iteration")
    axes[1].set_ylabel("Absolute Error (log scale)")
    axes[1].set_title("Convergence Speed Comparison")
    axes[1].grid(True, which="both", alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab12", "lab12_worked_roots.png")


def bisection_root(f: ScalarFn, a: float, b: float, tol: float = 1e-10, max_iter: int = 200) -> tuple[float, int]:
    """Find root of f in [a, b] where f(a)*f(b) < 0; return (root, iterations)."""
    # TODO: Validate sign change, loop midpoint m = 0.5*(a+b) until |b - a|/2 < tol or f(m) == 0.
    raise NotImplementedError("Implement bisection_root")


def newton_raphson_root(
    f: ScalarFn, df: ScalarFn, x0: float, tol: float = 1e-10, max_iter: int = 100
) -> tuple[float, int]:
    """Find root starting from x0 using x_{n+1} = x_n - f(x_n)/df(x_n)."""
    # TODO: Guard against zero derivative |df(x)| < 1e-14 and stop when |dx| < tol.
    raise NotImplementedError("Implement newton_raphson_root")


def safe_hybrid_root(
    f: ScalarFn, df: ScalarFn, a: float, b: float, tol: float = 1e-12, max_iter: int = 200
) -> tuple[float, int]:
    """Bracket-safe Newton + Bisection hybrid solver on [a, b]."""
    # TODO: Maintain bracket [a, b]; try Newton step, accept only if strictly inside (a, b), else bisect.
    raise NotImplementedError("Implement safe_hybrid_root")


def main() -> None:
    worked_example_roots()

    def check_bisect() -> None:
        root, iters = bisection_root(lambda x: math.cos(x) - x, 0.0, 1.0)
        assert_allclose(root, 0.7390851332, atol=1e-8, label="bisection cos(x)-x")
        print(f"  bisection converged in {iters} iterations")

    def check_newton() -> None:
        root, iters = newton_raphson_root(lambda x: x**4 - x - 10.0, lambda x: 4.0 * x**3 - 1.0, 2.0)
        assert_allclose(root, 1.8555845286, atol=1e-8, label="newton x^4-x-10")
        print(f"  Newton-Raphson converged in {iters} iterations")

    def check_hybrid() -> None:
        func = lambda x: x * math.exp(x) - 2.0
        deriv = lambda x: (1.0 + x) * math.exp(x)
        root, iters = safe_hybrid_root(func, deriv, 0.5, 1.5)
        ref = optimize.brentq(func, 0.5, 1.5)
        assert_allclose(root, ref, atol=1e-10, label="safe_hybrid_root")
        print(f"  hybrid converged in {iters} iterations")

    run_task("Task 1: bisection_root", check_bisect)
    run_task("Task 2: newton_raphson_root", check_newton)
    run_task("Task 3: safe_hybrid_root", check_hybrid)


if __name__ == "__main__":
    main()
