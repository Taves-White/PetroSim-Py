"Entry point. Runs the base case and the permeability sensitivity case"

from parameters import Permeability, Permeability_low, Permeability_high
from reservoir import run_simulation
from visualization import plot_pressure_history, plot_sensitivity


def main():
    print("PetroSim-Py-1D reservoir pressure simulator")
    print("-" * 50)

    # --- Base case ---
    x, p_final, snaps, info = run_simulation(Permeability)
    print(f"Base case: k = {Permeability:.1e} m^2")
    print(f"Hydraulic diffusivity alpha: {info['alpha']:.4f} m^2/s")
    print(f"Time step dt: {info['dt']:.2f} s")
    print(f"Fourier number Fo: {info['Fo']:.3f}")
    print(f"Number of time steps: {info['nsteps']}")

    if info["Fo"] <= 0.5:
        print("STABILITY CHECK: PASSED (Fo <= 0.5)")
    else:
        print("STABILITY CHECK: FAILED - reduce dt")

    print(f"Final pressure at x = 0: {p_final[0] / 1e6:.2f} MPa")
    print(f"Final pressure at x = L: {p_final[-1] / 1e6:.2f} MPa")

    f1 = plot_pressure_history(x, snaps, "Pressure history (base case)", "pressure_history_base_case.png")
    print(f"\nSaved: {f1}")

    # --- Sensitivity cases ---
    x, p_low, _, info_low = run_simulation(Permeability_low)
    _, p_high, _, info_high = run_simulation(Permeability_high)

    for label, permeability, pressure, case_info in (
        ("Low", Permeability_low, p_low, info_low),
        ("High", Permeability_high, p_high, info_high),
    ):
        print(f"\n{label} permeability case: k = {permeability:.1e} m^2")
        print(f"Hydraulic diffusivity alpha: {case_info['alpha']:.4f} m^2/s")
        print(f"Time step dt: {case_info['dt']:.2f} s")
        print(f"Fourier number Fo: {case_info['Fo']:.3f}")
        if case_info["Fo"] <= 0.5:
            print("STABILITY CHECK: PASSED (Fo <= 0.5)")
        else:
            print("STABILITY CHECK: FAILED - reduce dt")
        print(f"Final pressure at x = 0: {pressure[0] / 1e6:.2f} MPa")
        print(f"Final pressure at x = L: {pressure[-1] / 1e6:.2f} MPa")

    f2 = plot_sensitivity(x, p_low, p_high, "permeability_sensitivity.png")
    print(f"\nSaved: {f2}")


if __name__ == "__main__":
    main()