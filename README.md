# PetroSim-Py

A small educational 1D reservoir pressure simulator.

## Equation

dp/dt = alpha*d2p/dx2   alpha = k/ (phi*mu*ct)

Solved with the explicit finite difference method:

p(i, n+1) = p(i,n) + Fo[p(i+1,n)-2p(i,n) + p(i-1,n)]

Fo = alpha*dt / dx^2, stability requires Fo <= 0.5

## Boundary conditions

-x = 0: fixed pressure, p = 15MPa (constant-pressure boundary)
-x = l: sealed, dp/dx = 0 (no-flow boundary)

Initial pressure 20MPa everywhere. k = 100 mD, phi = 0.2, mu = 1 cp, ct =1e-9/Pa.


## Run 

  .venv\Scripts\Activate
  python main.py

Plots are written to results/.

## Assumptions and limitations

Single phase, 1D, constant rock and fluid properties, no wells, no gravity, no capillary pressure. Educational version 1.0

## Simulation Results

### Base Case Pressure Distribution
Pressure vs. distance at 1, 3, 6, and 10 days. Left boundary fixed at 15 MPa, right boundary sealed (no-flow).

![Base Case Pressure Distribution](pressure_history_base_case.png)

### Permeability Sensitivity
Comparison of low permeability (~50 mD) vs high permeability (~200 mD) at the final simulation time.

![Permeability Sensitivity](permeability_sensitivity.png)


