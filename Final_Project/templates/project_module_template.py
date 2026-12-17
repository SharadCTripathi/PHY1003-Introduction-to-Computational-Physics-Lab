"""Reusable template for the Final Project Python solver module."""

from __future__ import annotations

import numpy as np


def run_simulation(params: dict[str, float]) -> dict[str, np.ndarray]:
    """Implement your group's core computational physics model here.

    Parameters
    ----------
    params : dict[str, float]
        Physical and numerical parameters (e.g., step size dt, mass, etc.).

    Returns
    -------
    dict[str, np.ndarray]
        Dictionary of arrays (e.g., time, state variables, conserved quantities).
    """
    raise NotImplementedError("Implement your project physics solver in project_module_template.py")


def verify_conservation_or_convergence(results: dict[str, np.ndarray]) -> None:
    """Add quantitative sanity checks (energy drift, analytical limit, step-size convergence)."""
    raise NotImplementedError("Add project verification checks")
