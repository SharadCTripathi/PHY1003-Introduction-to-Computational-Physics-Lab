"""Lab 09: Random Numbers, Binomial Distribution, and Central Limit Theorem.

Run from the repository root:
    python -m Module3_Mathematical_Physics_II.Lab09_Random_Numbers_CLT.lab09_starter
"""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure
from src.seeding import get_lab_params, reg_to_rng

REGISTRATION_NUMBER = "24PHY0000"


def worked_example_mc_and_binomial(rng: np.random.Generator, output_path=None) -> None:
    """Plot Monte Carlo pi convergence and Binomial PMF for n=12 coin tosses."""
    sample_counts = np.array([100, 500, 2000, 10000, 50000])
    pi_errors = []
    for count in sample_counts:
        pts = rng.uniform(-1.0, 1.0, size=(count, 2))
        inside = np.sum(pts[:, 0] ** 2 + pts[:, 1] ** 2 <= 1.0)
        pi_est = 4.0 * inside / count
        pi_errors.append(abs(pi_est - math.pi))

    heads = np.arange(0, 13)
    probs = [math.comb(12, int(k)) * (0.5**12) for k in heads]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].loglog(sample_counts, pi_errors, "o-", color="navy", label=r"$|\pi_{\mathrm{est}} - \pi|$")
    axes[0].loglog(sample_counts, 1.0 / np.sqrt(sample_counts), "--", color="gray", label=r"$1/\sqrt{N}$")
    axes[0].set_xlabel("Samples N")
    axes[0].set_ylabel("Absolute Error")
    axes[0].set_title("Monte Carlo Estimation of pi")
    axes[0].grid(True, which="both", alpha=0.35)
    axes[0].legend()

    axes[1].bar(heads, probs, color="steelblue", edgecolor="white")
    axes[1].set_xlabel("Number of Heads (k)")
    axes[1].set_ylabel("Probability P(k)")
    axes[1].set_title("Binomial Distribution (n = 12, p = 0.5)")
    axes[1].grid(True, axis="y", alpha=0.35)

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab09", "lab09_worked_mc_binomial.png")


def lcg_uniform(seed: int, count: int) -> np.ndarray:
    """Generate `count` pseudo-random numbers in [0, 1) via X_{n+1} = (a*X_n + c) mod m."""
    # TODO: Use constants m = 2**32, a = 1664525, c = 1013904223.
    raise NotImplementedError("Implement lcg_uniform")


def binomial_pmf(n: int, k: int, p: float = 0.5) -> float:
    """Compute exact Binomial probability C(n, k) * p^k * (1 - p)^(n - k)."""
    # TODO: Use math.comb(n, k) * (p**k) * ((1 - p)**(n - k)).
    raise NotImplementedError("Implement binomial_pmf")


def central_limit_demo(sample_size: int, n_experiments: int, rng: np.random.Generator) -> np.ndarray:
    """Draw `n_experiments` sample means of size `sample_size` from Uniform(0, 1)."""
    # TODO: Draw array of shape (n_experiments, sample_size) from rng.uniform(0, 1) and average along axis=1.
    raise NotImplementedError("Implement central_limit_demo")


def main() -> None:
    rng = reg_to_rng(REGISTRATION_NUMBER, "LAB09")
    params = get_lab_params(REGISTRATION_NUMBER, "LAB09")
    print(f"Student {REGISTRATION_NUMBER} -> n_trials = {params['n_trials']}")
    worked_example_mc_and_binomial(rng)

    def check_lcg() -> None:
        vals = lcg_uniform(42, 1000)
        assert len(vals) == 1000 and np.all((vals >= 0.0) & (vals < 1.0))
        assert 0.4 < float(np.mean(vals)) < 0.6

    def check_binom() -> None:
        assert_allclose(binomial_pmf(6, 2, 0.5), 15.0 / 64.0, label="Binomial(6, 2)")

    def check_clt() -> None:
        means = central_limit_demo(30, 5000, rng)
        assert_allclose(np.mean(means), 0.5, atol=0.02, label="CLT mean")
        expected_std = math.sqrt(1.0 / 12.0) / math.sqrt(30.0)
        assert_allclose(np.std(means), expected_std, rtol=0.1, label="CLT std")

    run_task("Task 1: lcg_uniform", check_lcg)
    run_task("Task 2: binomial_pmf", check_binom)
    run_task("Task 3: central_limit_demo", check_clt)


if __name__ == "__main__":
    main()
