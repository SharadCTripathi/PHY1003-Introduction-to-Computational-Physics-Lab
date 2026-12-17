"""Matplotlib output helpers for CLI (.py) and Notebook (.ipynb) workflows."""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt


def get_output_dir(lab_name: str) -> Path:
    """Return (and create) outputs/<lab_name> inside the repository root."""
    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "outputs" / lab_name
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def finalize_figure(
    fig: matplotlib.figure.Figure,
    lab_name: str,
    filename: str,
    show: bool | None = None,
) -> Path:
    """Save a figure cleanly to outputs/<lab_name>/<filename> and optionally display it."""
    save_path = get_output_dir(lab_name) / filename
    fig.tight_layout()
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    print(f"[PLOT SAVED] {save_path}")

    should_show = show if show is not None else os.environ.get("PHY1003_NO_SHOW", "0") != "1"
    if should_show and matplotlib.get_backend().lower() != "agg":
        plt.show()
    else:
        plt.close(fig)
    return save_path
