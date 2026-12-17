"""Lab 04: Data Interpolation and Least-Squares Curve Fitting.

Run from the repository root:
    python -m Module1_Basic_Data_Operations.Lab04_Interpolation_Curve_Fitting.lab04_starter
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "experimental_motion.csv"


def worked_example_curve_fits(time_arr: np.ndarray, position: np.ndarray, output_path=None) -> None:
    """Compare 1st- and 2nd-order polynomial fits and plot residuals."""
    lin_coeffs = np.polyfit(time_arr, position, 1)
    quad_coeffs = np.polyfit(time_arr, position, 2)
    t_dense = np.linspace(time_arr.min(), time_arr.max(), 200)

    y_lin = np.polyval(lin_coeffs, time_arr)
    y_quad = np.polyval(quad_coeffs, time_arr)
    print(f"Worked 2nd-order fit: {quad_coeffs[0]:.3f}t^2 + {quad_coeffs[1]:.3f}t + {quad_coeffs[2]:.3f}")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].scatter(time_arr, position, color="black", label="Measured position")
    axes[0].plot(t_dense, np.polyval(lin_coeffs, t_dense), "--", color="steelblue", label="Linear fit")
    axes[0].plot(t_dense, np.polyval(quad_coeffs, t_dense), "-", color="darkorange", linewidth=2, label="Quadratic fit")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Position (m)")
    axes[0].set_title("Linear vs. Quadratic Least-Squares Fit")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].axhline(0.0, color="gray", linestyle=":")
    axes[1].plot(time_arr, position - y_lin, "o--", color="steelblue", label="Linear residuals")
    axes[1].plot(time_arr, position - y_quad, "s-", color="darkorange", label="Quadratic residuals")
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Residual y - y_fit (m)")
    axes[1].set_title("Fit Residuals")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab04", "lab04_worked_curve_fits.png")


def linear_fit_scratch(x: np.ndarray, y: np.ndarray) -> tuple[float, float, float]:
    """Compute slope m, intercept c, and sum of squared errors (SSE) from normal equations."""
    # TODO: Compute sums sx, sy, sxx, sxy without calling np.polyfit or scipy.
    raise NotImplementedError("Implement linear_fit_scratch")


def linear_interpolate(x: np.ndarray, y: np.ndarray, x_query: float) -> float:
    """Perform piecewise linear interpolation for sorted array x at x_query."""
    # TODO: Validate x[0] <= x_query <= x[-1], locate bracket [x[i], x[i+1]], and interpolate.
    raise NotImplementedError("Implement linear_interpolate")


def polynomial_fit_scratch(x: np.ndarray, y: np.ndarray, degree: int) -> np.ndarray:
    """Return coefficients [a_0, a_1, ..., a_d] for y = sum(a_k * x^k) using normal equations."""
    # TODO: Assemble (degree+1)x(degree+1) matrix M[j, k] = sum(x**(j+k)) and b[j] = sum(y * x**j).
    raise NotImplementedError("Implement polynomial_fit_scratch")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    time_arr = df["time_s"].to_numpy()
    position = df["position_m"].to_numpy()
    worked_example_curve_fits(time_arr, position)

    def check_linear() -> None:
        xs = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
        ys = np.array([2.0, 3.0, 5.0, 7.0, 11.0])
        m, c, sse = linear_fit_scratch(xs, ys)
        m_ref, c_ref = np.polyfit(xs, ys, 1)
        assert_allclose([m, c], [m_ref, c_ref], label="linear fit (m, c)")
        assert sse >= 0.0

    def check_interp() -> None:
        xs = np.array([1.0, 1.4, 1.8, 2.2])
        ys = np.array([3.49, 4.82, 5.96, 6.50])
        val = linear_interpolate(xs, ys, 1.6)
        assert_allclose(val, 5.39, label="linear_interpolate(1.6)")

    def check_poly() -> None:
        coeffs = polynomial_fit_scratch(time_arr, position, 2)
        ref = np.polyfit(time_arr, position, 2)[::-1]
        assert_allclose(coeffs, ref, rtol=1e-3, label="quadratic normal equations")

    run_task("Task 1: linear_fit_scratch", check_linear)
    run_task("Task 2: linear_interpolate", check_interp)
    run_task("Task 3: polynomial_fit_scratch", check_poly)


if __name__ == "__main__":
    main()
