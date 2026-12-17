"""Lightweight self-check and task-execution helpers for PHY1003 labs."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, TypeVar

import numpy as np

T = TypeVar("T")


@dataclass(frozen=True)
class CheckResult:
    """Structured result for a student lab task check."""

    name: str
    passed: bool
    message: str


def assert_shape(arr: np.ndarray, expected_shape: tuple[int, ...], label: str = "array") -> None:
    """Verify array shape with a beginner-friendly error message."""
    actual = np.asarray(arr).shape
    if actual != expected_shape:
        raise AssertionError(f"{label} expected shape {expected_shape}, got {actual}.")


def assert_allclose(
    actual: Any,
    expected: Any,
    rtol: float = 1e-4,
    atol: float = 1e-6,
    label: str = "result",
) -> None:
    """Verify numerical closeness with a clear diagnostic message."""
    actual_arr = np.asarray(actual, dtype=float)
    expected_arr = np.asarray(expected, dtype=float)
    if not np.allclose(actual_arr, expected_arr, rtol=rtol, atol=atol):
        max_diff = float(np.max(np.abs(actual_arr - expected_arr)))
        raise AssertionError(
            f"{label} mismatch (max |diff| = {max_diff:.3e}; expected {expected_arr}, got {actual_arr})."
        )


def run_task(task_name: str, fn: Callable[[], T]) -> T | None:
    """Execute a student TODO task cleanly, distinguishing pending TODOs from bugs."""
    try:
        result = fn()
        print(f"[PASS] {task_name}")
        return result
    except NotImplementedError:
        print(f"[TODO] {task_name} is not implemented yet.")
        return None
    except Exception as exc:  # noqa: BLE001 - intentional beginner diagnostic print
        print(f"[FAIL] {task_name}: {type(exc).__name__}: {exc}")
        return None
