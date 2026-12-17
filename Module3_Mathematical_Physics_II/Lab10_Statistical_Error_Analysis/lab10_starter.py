"""Lab 10: Statistical Analysis and Measurement Error Propagation.

Run from the repository root:
    python -m Module3_Mathematical_Physics_II.Lab10_Statistical_Error_Analysis.lab10_starter
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "class_measurements.csv"


def worked_example_distribution(heights: np.ndarray, output_path=None) -> None:
    """Plot height distribution with mean, 1-sigma, 2-sigma bands, and Gaussian fit."""
    mean_h = float(np.mean(heights))
    std_h = float(np.std(heights, ddof=1))
    print(f"Worked height stats -> mean = {mean_h:.2f} cm, sample std = {std_h:.2f} cm")

    x_grid = np.linspace(heights.min() - 5.0, heights.max() + 5.0, 200)
    gauss = (1.0 / (std_h * math.sqrt(2.0 * math.pi))) * np.exp(-0.5 * ((x_grid - mean_h) / std_h) ** 2)

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.hist(heights, bins=9, density=True, color="steelblue", alpha=0.75, edgecolor="white", label="Measured heights")
    ax.plot(x_grid, gauss, color="crimson", linewidth=2, label="Gaussian PDF")
    ax.axvline(mean_h, color="black", linestyle="-", label=f"Mean = {mean_h:.1f} cm")
    ax.axvspan(mean_h - std_h, mean_h + std_h, color="gold", alpha=0.2, label="1-sigma band")
    ax.set_xlabel("Height (cm)")
    ax.set_ylabel("Probability Density")
    ax.set_title("Lab 10: Statistical Distribution of Experimental Heights")
    ax.legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab10", "lab10_worked_statistics.png")


def summary_statistics_scratch(values: list[float]) -> dict[str, float]:
    """Return mean, median, q1, q3, and sample standard deviation (ddof=1) without NumPy stats."""
    # TODO: Sort a copy of values, compute mean, median, lower/upper quartiles, and sample std.
    raise NotImplementedError("Implement summary_statistics_scratch")


def rod_area_relative_error(diameter_cm: float, rel_err_d: float, n_samples: int = 20000) -> tuple[float, float]:
    """Compare analytical (2*rel_err_d) vs Monte Carlo relative error in area A = pi*d^2/4."""
    # TODO: Sample d ~ Normal(diameter_cm, rel_err_d * diameter_cm), compute A, return (analytical_rel, mc_rel).
    raise NotImplementedError("Implement rod_area_relative_error")


def find_outliers(values: list[float], z_thresh: float = 2.0) -> list[float]:
    """Return values whose |x - mean| / std_sample > z_thresh."""
    # TODO: Reuse summary_statistics_scratch(values).
    raise NotImplementedError("Implement find_outliers")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    heights = df["height_cm"].to_numpy()
    worked_example_distribution(heights)

    def check_stats() -> None:
        stats = summary_statistics_scratch([10.0, 20.0, 30.0, 40.0, 50.0])
        assert_allclose(stats["mean"], 30.0, label="mean")
        assert_allclose(stats["median"], 30.0, label="median")
        assert_allclose(stats["std_sample"], np.std([10, 20, 30, 40, 50], ddof=1), label="std_sample")

    def check_error_prop() -> None:
        ana, mc = rod_area_relative_error(2.0, 0.001)
        assert_allclose(ana, 0.002, label="analytical area rel err")
        assert_allclose(mc, 0.002, rtol=0.05, label="MC area rel err")

    def check_outliers() -> None:
        outs = find_outliers(heights.tolist(), z_thresh=2.0)
        print(f"  Found {len(outs)} height outliers beyond 2 sigma")

    run_task("Task 1: summary_statistics_scratch", check_stats)
    run_task("Task 2: rod_area_relative_error", check_error_prop)
    run_task("Task 3: find_outliers", check_outliers)


if __name__ == "__main__":
    main()
