"""Lab 22: Energy, Phase Space, and Classical SHM Scenarios."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_shm_phase(output_path=None) -> None:
    """Plot SHM kinetic/potential energy vs. displacement and phase-space ellipse."""
    mass, k, amp = 0.35, 130.0, 0.11
    omega = math.sqrt(k / mass)
    x_grid = np.linspace(-amp, amp, 200)
    pe = 0.5 * k * (x_grid**2)
    e_tot = 0.5 * k * (amp**2)
    ke = e_tot - pe

    theta = np.linspace(0.0, 2.0 * np.pi, 200)
    x_phase = amp * np.cos(theta)
    v_phase = -amp * omega * np.sin(theta)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(x_grid, pe, linewidth=2, color="navy", label="Potential Energy U(x)")
    axes[0].plot(x_grid, ke, linewidth=2, color="crimson", label="Kinetic Energy K(x)")
    axes[0].axhline(e_tot, linestyle="--", color="black", label="Total Energy E")
    axes[0].set_xlabel("Displacement x (m)")
    axes[0].set_ylabel("Energy (J)")
    axes[0].set_title("SHM Energy vs. Displacement")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(x_phase, v_phase, linewidth=2, color="teal")
    axes[1].set_xlabel("Position x (m)")
    axes[1].set_ylabel("Velocity v (m/s)")
    axes[1].set_title("SHM Phase-Space Ellipse (x, v)")
    axes[1].grid(True, alpha=0.35)

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab22", "lab22_worked_phase.png")


def shm_energy_profiles(
    mass: float, k: float, amplitude: float, n_pts: int = 200
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return (x, KE, PE, E_total) across x in [-amplitude, +amplitude]."""
    # TODO: PE = 0.5*k*x^2; E_tot = 0.5*k*amplitude^2; KE = E_tot - PE.
    raise NotImplementedError("Implement shm_energy_profiles")


def vibrating_platform_max_amplitude(freq_hz: float, g: float = 9.81) -> float:
    """Compute critical vertical SHM amplitude A = g / (2*pi*f)^2 at which mass loses contact."""
    # TODO: omega = 2*pi*freq_hz; return g / (omega**2).
    raise NotImplementedError("Implement vibrating_platform_max_amplitude")


def inelastic_block_spring_amplitude(m_moving: float, v_in: float, m_spring: float, k: float) -> float:
    """Block m_moving at speed v_in sticks to resting block m_spring attached to spring k.

    Return maximum compression amplitude A of resulting SHM.
    """
    # TODO: v_common = m_moving*v_in / (m_moving + m_spring); equate 0.5*(m1+m2)*v_common^2 == 0.5*k*A^2.
    raise NotImplementedError("Implement inelastic_block_spring_amplitude")


def main() -> None:
    worked_example_shm_phase()

    def check_energy() -> None:
        x, ke, pe, tot = shm_energy_profiles(0.35, 130.0, 0.11)
        assert_allclose(tot, np.full_like(x, 0.5 * 130.0 * 0.11**2), label="constant E_total")
        assert_allclose(ke[0], 0.0, atol=1e-10, label="KE at turning point")
        assert np.max(pe) > 0.0

    def check_platform() -> None:
        # At f = 5 Hz, loss of contact occurs near A = 9.94e-3 m
        amp = vibrating_platform_max_amplitude(5.0, g=9.81)
        assert_allclose(amp, 9.81 / ((10.0 * math.pi) ** 2), label="platform separation amplitude")

    def check_stick() -> None:
        amp = inelastic_block_spring_amplitude(2.0, 6.0, 2.0, 100.0)
        assert_allclose(amp, 0.6, label="inelastic spring amplitude")

    run_task("Task 1: shm_energy_profiles", check_energy)
    run_task("Task 2: vibrating_platform_max_amplitude", check_platform)
    run_task("Task 3: inelastic_block_spring_amplitude", check_stick)


if __name__ == "__main__":
    main()
