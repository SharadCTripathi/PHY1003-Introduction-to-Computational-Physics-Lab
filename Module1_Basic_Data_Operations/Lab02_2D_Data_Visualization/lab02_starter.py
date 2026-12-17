"""Lab 02: Data Taxonomy and Two-Dimensional Visualization.

Run from the repository root:
    python -m Module1_Basic_Data_Operations.Lab02_2D_Data_Visualization.lab02_starter
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.checks import run_task
from src.plotting import finalize_figure

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "class_measurements.csv"


def worked_example_measurements(df: pd.DataFrame, output_path=None) -> None:
    """Plot height vs. weight scatter and weight histogram with mean/median lines."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    axes[0].scatter(df["height_cm"], df["weight_kg"], color="teal", alpha=0.8, edgecolor="k")
    axes[0].set_xlabel("Height (cm)")
    axes[0].set_ylabel("Weight (kg)")
    axes[0].set_title("Height vs. Weight Correlation")
    axes[0].grid(True, alpha=0.35)

    weights = df["weight_kg"].to_numpy()
    axes[1].hist(weights, bins=8, color="steelblue", edgecolor="white", alpha=0.85)
    axes[1].axvline(np.mean(weights), color="crimson", linestyle="--", linewidth=2, label=f"Mean = {np.mean(weights):.1f} kg")
    axes[1].axvline(np.median(weights), color="darkorange", linestyle=":", linewidth=2, label=f"Median = {np.median(weights):.1f} kg")
    axes[1].set_xlabel("Weight (kg)")
    axes[1].set_ylabel("Frequency")
    axes[1].set_title("Weight Distribution")
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab02", "lab02_worked_measurements.png")


def classify_columns() -> dict[str, tuple[str, str]]:
    """Classify each column of class_measurements.csv by Type and Sub-type."""
    # TODO: Map 'student_id', 'batch', 'coding_confidence', 'age_years', 'height_cm', 'weight_kg'
    # to ("Qualitative"|"Quantitative", "Nominal"|"Ordinal"|"Discrete"|"Continuous").
    raise NotImplementedError("Implement classify_columns")


def plot_2d_dashboard(df: pd.DataFrame) -> Path:
    """Generate a 2x2 subplot figure (scatter, histogram, bar, pie) and save it."""
    # TODO: Build a 2x2 Matplotlib figure and call finalize_figure(fig, "Lab02", "dashboard_2d.png").
    raise NotImplementedError("Implement plot_2d_dashboard")


def compute_histogram_bins(values: list[float], n_bins: int) -> tuple[list[float], list[int]]:
    """Compute histogram bin edges and counts from scratch without np.histogram."""
    # TODO: Compute min_v, max_v, bin width, edges, and loop over values to count frequencies.
    raise NotImplementedError("Implement compute_histogram_bins")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} rows from {DATA_PATH.name}")
    worked_example_measurements(df)

    def check_classify() -> None:
        mapping = classify_columns()
        assert mapping["batch"] == ("Qualitative", "Nominal")
        assert mapping["coding_confidence"] == ("Qualitative", "Ordinal")
        assert mapping["age_years"] == ("Quantitative", "Discrete")
        assert mapping["height_cm"] == ("Quantitative", "Continuous")

    def check_dashboard() -> None:
        saved = plot_2d_dashboard(df)
        assert saved.exists()

    def check_hist() -> None:
        vals = df["weight_kg"].tolist()
        edges, counts = compute_histogram_bins(vals, 6)
        assert len(edges) == 7 and len(counts) == 6
        assert sum(counts) == len(vals)

    run_task("Task 1: classify_columns", check_classify)
    run_task("Task 2: plot_2d_dashboard", check_dashboard)
    run_task("Task 3: compute_histogram_bins", check_hist)


if __name__ == "__main__":
    main()
