import numpy as np
from sys import exit
import ringen.surface_objects as so
import ringen.cell_objects as co
import ringen.file_generator as fg
import ringen.universe_objects as uo

exit()

# make ideal pins
F = uo.uni_pin_descriptor(["fuel", "water"], [0.5], [0.1])

# make ideal lattices
L1 = uo.uni_lat_sq_descriptor(0, 0, 3, 3, 3, 0.15,
                                [F, F, F,
                                 F, F, F,
                                 F, F, F],
                                 'water2')

L2 = uo.uni_lat_sq_descriptor(0, 0, 5, 5, 10, 0.25,
                                 [L1, L1, L1, L1, L1,
                                 L1, L1, L1, L1, L1,
                                 L1, L1, L1, L1, L1,
                                 L1, L1, L1, L1, L1,
                                 L1, L1, L1, L1, L1],
                                 'water')

for j in range(1):
    rL2 = L2.create_sample("L2", uncertainties=False)

    geometry_string = "%------define lattice universes------\n"
    geometry_string += rL2.string()

    base_file_path = "/home/aurja130/SERPENT_inputs/presentation/pres_base"
    output_file_name = f"example_phi{j}_inp"
    output_dir = "/home/aurja130/SERPENT_inputs/presentation2/unperturbed/"
    label = "%_IMPORT_GEOMETRY"

    fg.insert_geometry_into_base_file(base_file_path, output_file_name, output_dir, geometry_string, placeholder=label)

for j in range(100):
    rL2 = L2.create_sample("L2", uncertainties=True)

    geometry_string = "%------define lattice universes------\n"
    geometry_string += rL2.string()

    base_file_path = "/home/aurja130/SERPENT_inputs/presentation/pres_base"
    output_file_name = f"file_{j}_inp"
    output_dir = "/home/aurja130/SERPENT_inputs/presentation2/perturbed/"
    label = "%_IMPORT_GEOMETRY"

    fg.insert_geometry_into_base_file(base_file_path, output_file_name, output_dir, geometry_string, placeholder=label)