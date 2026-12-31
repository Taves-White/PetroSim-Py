"Grid, diffusitivity, and the explicit finite difference solver"

import numpy as np

from parameters import (
    Compressibility,
    Dx,
    initial_pressure,
    Left_pressure,
    Num_cells,
    Porosity,
    Reservoir_length,
    Target_FO,
    Total_time,
    Viscosity,
)

def hydraulic_diffusivity(k):
    """alpha = k/(Porosity*Viscosity*Compressibility) [m^2/s]"""
    return k/(Porosity*Viscosity*Compressibility)

def create_grid():
    """x = 0, 20, 40, ..., 1000 m """
    return np.linspace(0.0, Reservoir_length, Num_cells)

def time_Step(alpha, dx, Fo):
    """dt = Fo*dx^2/alpha [s]"""
    return Fo * dx**2 / alpha


def run_simulation(k, save_times_days=(1, 3, 6, 10)):
    alpha = hydraulic_diffusivity(k)
    dt = time_Step(alpha, Dx, Target_FO)
    Fo = alpha * dt / Dx**2

    x = create_grid()
    p = np.full(Num_cells, initial_pressure)  # initial pressure distribution

    nsteps = int(np.ceil(Total_time / dt))
    save_at = {
        int(round(t * 86400 / dt)): t for t in save_times_days
    }  # convert days to time steps
    snapshots = []

    for n in range(nsteps + 1):
        if n in save_at:
            snapshots.append((save_at[n], p.copy()))

        if n < nsteps:
            p_new = p.copy()
            p_new[1:-1] = p[1:-1] + Fo * (
                p[2:] - 2 * p[1:-1] + p[:-2]
            )
            p_new[0] = Left_pressure
            p_new[-1] = p[-2]
            p = p_new

    info = {"alpha": alpha, "dt": dt, "Fo": Fo, "nsteps": nsteps}
    return x, p, snapshots, info
