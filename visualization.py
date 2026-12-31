"""Plotting. Saves PNG files into the results folder."""

import os
import matplotlib.pyplot as plt

RESULTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results"
)


def plot_pressure_history(x, snapshots, title, filename):
    if not snapshots:
        raise ValueError("Pressure history requires at least one snapshot.")

    os.makedirs(RESULTS_DIR, exist_ok=True)

    plt.figure(figsize=(8, 5))
    for t_days, p in snapshots:
        plt.plot(x, p / 1e6, label=f"t = {t_days} days")

    plt.xlabel("Distance [m]")
    plt.ylabel("Pressure [MPa]")
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    path = os.path.join(RESULTS_DIR, filename)
    plt.savefig(path, dpi=150)
    # Keep this figure open so the sensitivity plot can display alongside it.
    plt.show(block=False)
    return path


def plot_sensitivity(x, p_low, p_high, filename):
    os.makedirs(RESULTS_DIR, exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.plot(x, p_low / 1e6, label="Low Permeability (~50 mD)")
    plt.plot(x, p_high / 1e6, label="High Permeability (~200 mD)")

    plt.xlabel("Distance [m]")
    plt.ylabel("Pressure [MPa]")
    plt.title("Permeability sensitivity at final time")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    path = os.path.join(RESULTS_DIR, filename)
    plt.savefig(path, dpi=150)
    plt.show()
    plt.close("all")
    return path