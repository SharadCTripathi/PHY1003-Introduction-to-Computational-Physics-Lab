"""Lab00 – Python Quickstart Refresher for PHY1003 Beginners.

Run from the repository root using Anaconda Prompt:
    python -m setup.Lab00_Python_Quickstart
"""

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from src.plotting import finalize_figure


def factorial_iterative(n: int) -> int:
    """Compute n! using a for-loop."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def permutation_npr(n: int, r: int) -> int:
    """Compute nPr = n! / (n - r)! using control statements and functions."""
    if r < 0 or r > n:
        raise ValueError("Require 0 <= r <= n")
    return factorial_iterative(n) // factorial_iterative(n - r)


def main() -> None:
    print("=== Lab00: Python Quickstart ===")
    print(f"5! = {factorial_iterative(5)}")
    print(f"P(6, 2) = {permutation_npr(6, 2)}")

    # Vectorized NumPy array example: y = x^2 - 4x + 5
    x = np.linspace(0.0, 5.0, 50)
    y = x**2 - 4.0 * x + 5.0

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, y, label=r"$y = x^2 - 4x + 5$", color="navy")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Lab00 Quickstart Plot")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    finalize_figure(fig, "Lab00", "quickstart_plot.png")


if __name__ == "__main__":
    main()
