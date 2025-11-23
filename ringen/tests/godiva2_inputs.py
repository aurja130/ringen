import numpy as np
from sys import exit
import ringen.surface_objects as so
import ringen.cell_objects as co
import ringen.file_generator as fg
import ringen.universe_objects as uo

# make ideal sphere

G = so.surf_sph_descriptor(0, 0, 0, 0, 0, 0, 8.7407, 0.00255)

for j in range(1):
    rG = G.create_sample_surf("1", uncertainties=False)

    geometry_string = rG.string_surf()

    base_file_path = "/home/aurja130/SERPENT_inputs/godiva2/godiva_base"
    output_file_name = f"godiva_phi0_inp"
    output_dir = "/home/aurja130/SERPENT_inputs/godiva2/unperturbed/"
    label = "%_IMPORT_GEOMETRY"

    fg.insert_geometry_into_base_file(base_file_path, output_file_name, output_dir, geometry_string, placeholder=label)

for j in range(1000):
    rG = G.create_sample_surf("1", uncertainties=True)

    geometry_string = rG.string_surf()

    base_file_path = "/home/aurja130/SERPENT_inputs/godiva2/godiva_base"
    output_file_name = f"godiva_{j}_inp"
    output_dir = "/home/aurja130/SERPENT_inputs/godiva2/perturbed/"
    label = "%_IMPORT_GEOMETRY"

    fg.insert_geometry_into_base_file(base_file_path, output_file_name, output_dir, geometry_string, placeholder=label)