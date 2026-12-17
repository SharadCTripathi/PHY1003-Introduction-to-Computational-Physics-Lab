"""Core repository integrity tests for PHY1003 (CI & local verification)."""

from __future__ import annotations

import importlib
import subprocess
import sys
from pathlib import Path

import nbformat
import pandas as pd

from src.checks import assert_allclose, assert_shape
from src.seeding import get_lab_params, roll_to_seed

REPO_ROOT = Path(__file__).resolve().parent.parent

ALL_LAB_MODULES = [
    "Module1_Basic_Data_Operations.Lab01_Intro_Scientific_Computing.lab01_starter",
    "Module1_Basic_Data_Operations.Lab02_2D_Data_Visualization.lab02_starter",
    "Module1_Basic_Data_Operations.Lab03_3D_Data_Visualization.lab03_starter",
    "Module1_Basic_Data_Operations.Lab04_Interpolation_Curve_Fitting.lab04_starter",
    "Module2_Mathematical_Physics_I.Lab05_Vector_Representation_Operations.lab05_starter",
    "Module2_Mathematical_Physics_I.Lab06_Scalar_Vector_Products_Fields.lab06_starter",
    "Module2_Mathematical_Physics_I.Lab07_Matrix_Operations_Gauss_Elimination.lab07_starter",
    "Module2_Mathematical_Physics_I.Lab08_Gauss_Jordan_Inverse_Eigenvalues.lab08_starter",
    "Module3_Mathematical_Physics_II.Lab09_Random_Numbers_CLT.lab09_starter",
    "Module3_Mathematical_Physics_II.Lab10_Statistical_Error_Analysis.lab10_starter",
    "Module3_Mathematical_Physics_II.Lab11_Numerical_Diff_Integration.lab11_starter",
    "Module3_Mathematical_Physics_II.Lab12_Root_Finding_Methods.lab12_starter",
    "Module3_Mathematical_Physics_II.Lab13_Solving_ODEs.lab13_starter",
    "Module3_Mathematical_Physics_II.Lab14_Introduction_to_PDEs.lab14_starter",
    "Module4_Particle_Dynamics_I.Lab15_Linear_Motion.lab15_solver",
    "Module4_Particle_Dynamics_I.Lab16_Work_Energy_Theorem.lab16_solver",
    "Module4_Particle_Dynamics_I.Lab17_Projectile_NonUniform_Motion.lab17_solver",
    "Module4_Particle_Dynamics_I.Lab18_1D_Particle_Collisions.lab18_solver",
    "Module4_Particle_Dynamics_I.Lab19_2D_Elastic_Inelastic_Collisions.lab19_solver",
    "Module4_Particle_Dynamics_I.Lab20_Conservation_Energy_Momentum.lab20_solver",
    "Module5_Particle_Dynamics_II.Lab21_Simple_Harmonic_Motion.lab21_solver",
    "Module5_Particle_Dynamics_II.Lab22_Energy_Phase_SHM.lab22_solver",
    "Module5_Particle_Dynamics_II.Lab23_Two_Body_Harmonic_Oscillator.lab23_solver",
    "Module5_Particle_Dynamics_II.Lab24_Anharmonic_Oscillator.lab24_solver",
    "Module5_Particle_Dynamics_II.Lab25_Damped_Harmonic_Oscillator.lab25_solver",
    "Module5_Particle_Dynamics_II.Lab26_Motion_With_Drag_Forces.lab26_solver",
]


def test_seeding_determinism_and_uniqueness() -> None:
    s1 = roll_to_seed("24BCE1001", "LAB01")
    s2 = roll_to_seed("24bce1001 ", "lab01")
    s3 = roll_to_seed("24BCE1002", "LAB01")
    assert s1 == s2
    assert s1 != s3
    for lab_num in (1, 5, 9, 15, 21):
        params = get_lab_params("24PHY0001", f"LAB{lab_num:02d}")
        assert isinstance(params, dict) and len(params) >= 3


def test_check_helpers() -> None:
    import numpy as np

    assert_shape(np.zeros((2, 3)), (2, 3))
    assert_allclose([1.0, 2.0], [1.0, 2.0])


def test_datasets_present_and_nonempty() -> None:
    for fname in (
        "class_measurements.csv",
        "experimental_motion.csv",
        "silso_sunspots_sample.csv",
        "nasa_giss_temp_sample.csv",
    ):
        df = pd.read_csv(REPO_ROOT / "data" / fname)
        assert len(df) >= 20


def test_all_26_lab_modules_import_and_have_main() -> None:
    assert len(ALL_LAB_MODULES) == 26
    for mod_name in ALL_LAB_MODULES:
        mod = importlib.import_module(mod_name)
        assert callable(getattr(mod, "main", None)), f"{mod_name} missing main()"


def test_notebooks_valid_nbformat() -> None:
    nbs = sorted(REPO_ROOT.rglob("*.ipynb"))
    # 12 module notebooks (Lab15-Lab26) + 1 final project template = 13
    assert len(nbs) == 13
    for nb_path in nbs:
        nb = nbformat.read(nb_path, as_version=4)
        nbformat.validate(nb)


def test_reference_figures_present() -> None:
    for idx in range(1, 27):
        fig_path = REPO_ROOT / "assets" / "figures" / f"lab{idx:02d}_example.png"
        assert fig_path.is_file() and fig_path.stat().st_size > 1000, f"Missing figure: {fig_path}"


def test_verify_environment_script() -> None:
    res = subprocess.run(
        [sys.executable, str(REPO_ROOT / "setup" / "verify_environment.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stdout + res.stderr
    assert "ENVIRONMENT READY FOR PHY1003" in res.stdout
