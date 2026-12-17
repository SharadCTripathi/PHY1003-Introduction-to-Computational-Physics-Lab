"""Shared utilities for PHY1003 – Introduction to Computational Physics."""

from src.checks import CheckResult, assert_allclose, assert_shape, run_task
from src.plotting import finalize_figure, get_output_dir
from src.seeding import get_lab_params, roll_to_rng, roll_to_seed

__all__ = [
    "CheckResult",
    "assert_allclose",
    "assert_shape",
    "finalize_figure",
    "get_lab_params",
    "get_output_dir",
    "roll_to_rng",
    "roll_to_seed",
    "run_task",
]
