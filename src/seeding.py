"""Deterministic student Registration Number seeding for PHY1003 labs.

Each student enters their university Registration Number once per lab.
The same Registration Number and lab identifier always generate identical
physical parameters for reproducible evaluation.
"""

from __future__ import annotations

import hashlib
from typing import Any

import numpy as np


def reg_to_seed(registration_number: str, lab_id: str) -> int:
    """Convert a student Registration Number and lab ID into a 32-bit integer seed."""
    cleaned = str(registration_number).strip().upper()
    if not cleaned:
        raise ValueError("registration_number must be a non-empty string.")
    digest = hashlib.sha256(f"{cleaned}:{lab_id.strip().upper()}".encode("utf-8")).digest()
    return int.from_bytes(digest[:4], byteorder="big", signed=False)


def reg_to_rng(registration_number: str, lab_id: str) -> np.random.Generator:
    """Return a seeded NumPy random generator for a student and lab."""
    return np.random.default_rng(reg_to_seed(registration_number, lab_id))


def get_lab_params(registration_number: str, lab_id: str) -> dict[str, Any]:
    """Return reproducible physical parameters for a given student and lab."""
    rng = reg_to_rng(registration_number, lab_id)
    key = lab_id.strip().upper()

    if key in {"LAB01", "LAB02", "LAB03", "LAB04"}:
        return {
            "slope": round(float(rng.uniform(1.5, 4.5)), 2),
            "intercept": round(float(rng.uniform(2.0, 12.0)), 2),
            "x_eval": round(float(rng.uniform(0.3, 1.2)), 3),
            "noise_std": 0.6,
        }

    if key in {"LAB05", "LAB06", "LAB07", "LAB08"}:
        vec_a = rng.integers(-6, 7, size=3).tolist()
        vec_b = rng.integers(-6, 7, size=3).tolist()
        if vec_a == [0, 0, 0]:
            vec_a = [2, -1, 3]
        if vec_b == [0, 0, 0]:
            vec_b = [-1, 4, 2]
        rhs = rng.integers(1, 12, size=3).tolist()
        return {"vec_a": vec_a, "vec_b": vec_b, "rhs": rhs}

    if key in {"LAB09", "LAB10", "LAB11", "LAB12", "LAB13", "LAB14"}:
        return {
            "n_trials": int(rng.integers(8, 15)),
            "coeff": round(float(rng.uniform(1.5, 5.0)), 2),
            "alpha": round(float(rng.uniform(0.05, 0.20)), 3),
        }

    if key in {"LAB15", "LAB16", "LAB17", "LAB18", "LAB19", "LAB20"}:
        return {
            "mass": round(float(rng.uniform(0.8, 3.5)), 2),
            "v0": round(float(rng.uniform(15.0, 35.0)), 2),
            "angle_deg": round(float(rng.uniform(25.0, 65.0)), 1),
            "restitution": round(float(rng.uniform(0.45, 0.90)), 2),
            "h0": round(float(rng.uniform(2.0, 10.0)), 2),
        }

    return {
        "mass": round(float(rng.uniform(0.25, 2.0)), 2),
        "k": round(float(rng.uniform(10.0, 60.0)), 2),
        "x0": round(float(rng.uniform(0.05, 0.25)), 3),
        "damping": round(float(rng.uniform(0.15, 0.90)), 2),
    }
