"""Lab 01: Introduction to Scientific Computing and Approximation Errors.

Run from the repository root:
    python -m Module1_Basic_Data_Operations.Lab01_Intro_Scientific_Computing.lab01_starter
"""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure
from src.seeding import get_lab_params

REGISTRATION_NUMBER = "24PHY0000"


def worked_example_series_and_errors(output_path=None) -> None:
    """Demonstrate geometric progression, rounding errors, and Taylor convergence plot."""
    first, ratio, count = 2.0, 0.5, 6
    geom_terms = [first * (ratio**i) for i in range(count)]
    print("Worked GP (a=2, r=0.5):", geom_terms)

    exact_val = 0.00545828
    truncated = math.floor(exact_val * 1000.0) / 1000.0
    rounded = round(exact_val, 3)
    print(f"3-decimal truncation error: {abs(exact_val - truncated):.8f}")
    print(f"3-decimal rounding   error: {abs(exact_val - rounded):.8f}")

    angle = math.pi / 3.0
    term_counts = np.arange(1, 8)
    sin_errors, cos_errors = [], []
    for n_terms in term_counts:
        sin_approx = sum(((-1) ** k) * (angle ** (2 * k + 1)) / math.factorial(2 * k + 1) for k in range(n_terms))
        cos_approx = sum(((-1) ** k) * (angle ** (2 * k)) / math.factorial(2 * k) for k in range(n_terms))
        sin_errors.append(max(abs(math.sin(angle) - sin_approx), 1e-16))
        cos_errors.append(max(abs(math.cos(angle) - cos_approx), 1e-16))

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.semilogy(term_counts, sin_errors, "o-", color="navy", label=r"$\sin(\pi/3)$ error")
    ax.semilogy(term_counts, cos_errors, "s--", color="crimson", label=r"$\cos(\pi/3)$ error")
    ax.set_xlabel("Number of Taylor Terms (n)")
    ax.set_ylabel("Absolute Error (log scale)")
    ax.set_title("Lab 01: Taylor Series Truncation Error")
    ax.grid(True, which="both", alpha=0.35)
    ax.legend()
    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab01", "lab01_worked_taylor.png")


def fibonacci_sequence(n: int) -> list[int]:
    """Return the first n Fibonacci numbers starting with [0, 1, ...]."""
    # TODO: Validate n >= 0, then build the list using a for-loop.
    raise NotImplementedError("Implement fibonacci_sequence")


def taylor_sin_table(x: float, max_terms: int) -> list[tuple[int, float, float, float]]:
    """Return (n_terms, approx, abs_error, pct_error) for sin(x) across 1..max_terms."""
    # TODO: Sum (-1)**k * x**(2*k+1) / math.factorial(2*k+1) for k = 0..n_terms-1.
    raise NotImplementedError("Implement taylor_sin_table")


def taylor_cos_fast(x: float, tol: float = 1e-12) -> tuple[float, int]:
    """Compute cos(x) using term recurrence without calling factorial() until |term| < tol."""
    # TODO: Start with term = 1.0, total = 1.0, and update term *= -x*x / ((2*k-1)*(2*k)).
    raise NotImplementedError("Implement taylor_cos_fast")


def main() -> None:
    params = get_lab_params(REGISTRATION_NUMBER, "LAB01")
    x_eval = params["x_eval"]
    print(f"Student {REGISTRATION_NUMBER} -> x_eval = {x_eval} rad")

    worked_example_series_and_errors()

    def check_fib() -> None:
        assert fibonacci_sequence(7) == [0, 1, 1, 2, 3, 5, 8]

    def check_sin() -> None:
        rows = taylor_sin_table(x_eval, 5)
        assert len(rows) == 5
        assert_allclose(rows[-1][1], math.sin(x_eval), rtol=1e-5, label="sin(x) 5 terms")

    def check_cos_fast() -> None:
        approx, terms_used = taylor_cos_fast(x_eval, tol=1e-12)
        assert_allclose(approx, math.cos(x_eval), rtol=1e-10, atol=1e-11, label="fast cos")
        print(f"  cos({x_eval}) converged in {terms_used} terms")

    run_task("Task 1: fibonacci_sequence", check_fib)
    run_task("Task 2: taylor_sin_table", check_sin)
    run_task("Task 3: taylor_cos_fast", check_cos_fast)


if __name__ == "__main__":
    main()
