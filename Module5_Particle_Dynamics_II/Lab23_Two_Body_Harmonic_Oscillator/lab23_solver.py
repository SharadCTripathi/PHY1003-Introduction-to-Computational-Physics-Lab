"""Lab 23: Two-Body Coupled Harmonic Oscillator and Normal Modes."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from src.checks import assert_allclose, run_task
from src.plotting import finalize_figure


def worked_example_coupled_beats(output_path=None) -> None:
    """Plot energy exchange beats and FFT normal-mode peaks for a coupled 2-mass oscillator."""
    m, k = 1.0, 4.0
    w1, w2 = math.sqrt(k / m), math.sqrt(3.0 * k / m)
    time_arr = np.linspace(0.0, 25.0, 1000)
    # Exact superposition when x1(0)=1, x2(0)=0
    x1 = 0.5 * (np.cos(w1 * time_arr) + np.cos(w2 * time_arr))
    x2 = 0.5 * (np.cos(w1 * time_arr) - np.cos(w2 * time_arr))

    freqs = np.fft.rfftfreq(len(time_arr), d=(time_arr[1] - time_arr[0]))
    spectrum = np.abs(np.fft.rfft(x1))

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.0))
    axes[0].plot(time_arr, x1, color="navy", label="Mass 1 (x1)")
    axes[0].plot(time_arr, x2, "--", color="crimson", label="Mass 2 (x2)")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Displacement (m)")
    axes[0].set_title("Coupled Oscillator Beats (x1(0)=1, x2(0)=0)")
    axes[0].grid(True, alpha=0.35)
    axes[0].legend()

    axes[1].plot(2.0 * np.pi * freqs, spectrum, color="teal")
    axes[1].axvline(w1, color="navy", linestyle="--", label=f"w1 = {w1:.2f} rad/s")
    axes[1].axvline(w2, color="crimson", linestyle="--", label=f"w2 = {w2:.2f} rad/s")
    axes[1].set_xlim(0.0, 6.0)
    axes[1].set_xlabel("Angular Frequency (rad/s)")
    axes[1].set_ylabel("FFT Amplitude")
    axes[1].set_title("Normal-Mode Frequency Spectrum")
    axes[1].grid(True, alpha=0.35)
    axes[1].legend()

    if output_path is not None:
        fig.tight_layout()
        fig.savefig(output_path, dpi=130, bbox_inches="tight")
        plt.close(fig)
    else:
        finalize_figure(fig, "Lab23", "lab23_worked_coupled.png")


def coupled_normal_frequencies(m: float, k: float) -> tuple[float, float]:
    """Return (omega_symmetric, omega_antisymmetric) for 2 masses and 3 equal springs k."""
    # TODO: Return (sqrt(k/m), sqrt(3*k/m)).
    raise NotImplementedError("Implement coupled_normal_frequencies")


def simulate_coupled_oscillator(
    m: float, k: float, x1_0: float, x2_0: float, dt: float = 0.005, t_max: float = 20.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate m x1'' = -k x1 + k(x2 - x1), m x2'' = -k x2 + k(x1 - x2) with RK4."""
    # TODO: State s = [x1, v1, x2, v2]; advance with RK4 and return (t, x1, x2).
    raise NotImplementedError("Implement simulate_coupled_oscillator")


def main() -> None:
    worked_example_coupled_beats()

    def check_modes() -> None:
        w1, w2 = coupled_normal_frequencies(1.0, 4.0)
        assert_allclose([w1, w2], [2.0, 2.0 * math.sqrt(3.0)], label="normal modes")

    def check_sim() -> None:
        time_arr, disp_1, disp_2 = simulate_coupled_oscillator(1.0, 10.0, 1.0, 1.0, dt=0.005, t_max=5.0)
        assert len(time_arr) == len(disp_1) == len(disp_2)
        assert_allclose(disp_1, disp_2, atol=1e-6, label="symmetric normal mode")

    run_task("Task 1: coupled_normal_frequencies", check_modes)
    run_task("Task 2: simulate_coupled_oscillator", check_sim)


if __name__ == "__main__":
    main()
