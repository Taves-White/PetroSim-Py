""" All reservoir and simulation inputs. SI units used throughout. """
"---Rock and Fluid Properties---"

Permeability = 1.0e-13  #m^2
Porosity = 0.2  #dimensionless
Viscosity = 1.0e-3  #Pa.s(1 cp)
Compressibility = 1.0e-9  #1/Pa

"---Reservoir Geometry---"
Reservoir_length = 1000.0 #m

"---Reservoir Grid---"
Num_cells = 51
Dx = Reservoir_length/(Num_cells-1) #m

"""---Simulation Time---"""
Target_FO = 0.4
Total_time = 10*86400.0 #s

"""---Initial and boundary conditions---"""
initial_pressure = 20.0e6   #Pa
Left_pressure = 15.0e6 #Pa

"""---Sensitivity cases---"""
Permeability_low = 5.0e-14 #m^2
Permeability_high = 2.0e-13 #m^2