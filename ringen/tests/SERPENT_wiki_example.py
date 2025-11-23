import numpy as np
import ringen.surface_objects as so
import ringen.cell_objects as co
import ringen.file_generator as fg
import ringen.universe_objects as uo
from sys import exit

# make ideal pins
FF = uo.uni_pin_descriptor(["fuelNoGad", "void", "Zircaloy4", "water"], [0.3975, 0.4125, 0.4750], [0.01, 0.01, 0.01])
GG = uo.uni_pin_descriptor(["fuelYesGad", "void", "Zircaloy4", "water"], [0.3975, 0.4125, 0.4750], [0.01, 0.01, 0.01])
ii = uo.uni_pin_descriptor(["water", "Zircaloy4", "water"], [0.5725, 0.6125], [0.01, 0.01])
cc = uo.uni_pin_descriptor(["water", "Zircaloy4", "water"], [0.5725, 0.6125], [0.01, 0.01])
ww = uo.uni_pin_descriptor(["water"], [], [])

lat1 = uo.uni_lat_sq_descriptor(0, 0, 19, 19, 1.26, 0.01,
                                [ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww,
                                 ww, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, ww,
                                 ww, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, ww,
                                 ww, FF, FF, GG, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, GG, FF, FF, ww,
                                 ww, FF, FF, FF, cc, FF, FF, FF, GG, FF, GG, FF, FF, FF, cc, FF, FF, FF, ww,
                                 ww, FF, FF, FF, FF, GG, FF, FF, FF, FF, FF, FF, FF, GG, FF, FF, FF, FF, ww,
                                 ww, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, ww,
                                 ww, FF, FF, FF, FF, FF, FF, GG, FF, FF, FF, GG, FF, FF, FF, FF, FF, FF, ww,
                                 ww, FF, FF, FF, GG, FF, FF, FF, FF, FF, FF, FF, FF, FF, GG, FF, FF, FF, ww,
                                 ww, FF, FF, cc, FF, FF, cc, FF, FF, ii, FF, FF, cc, FF, FF, cc, FF, FF, ww,
                                 ww, FF, FF, FF, GG, FF, FF, FF, FF, FF, FF, FF, FF, FF, GG, FF, FF, FF, ww,
                                 ww, FF, FF, FF, FF, FF, FF, GG, FF, FF, FF, GG, FF, FF, FF, FF, FF, FF, ww,
                                 ww, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, ww,
                                 ww, FF, FF, FF, FF, GG, FF, FF, FF, FF, FF, FF, FF, GG, FF, FF, FF, FF, ww,
                                 ww, FF, FF, FF, cc, FF, FF, FF, GG, FF, GG, FF, FF, FF, cc, FF, FF, FF, ww,
                                 ww, FF, FF, GG, FF, FF, cc, FF, FF, cc, FF, FF, cc, FF, FF, GG, FF, FF, ww,
                                 ww, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, ww,
                                 ww, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, FF, ww,
                                 ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww, ww],
                                 'water')

rlat1 = lat1.create_sample("lat1", uncertainties=False)

geometry_string = "%------define lattice universes------\n"
geometry_string += rlat1.string()

base_file_path = "/home/aurja130/SERPENT_inputs/SERPENT_wiki_example/example_base.sss2base"
output_file_name = f"example_phi0.sss2inp"
output_dir = "/home/aurja130/SERPENT_inputs/SERPENT_wiki_example/no_uncertainties/"
label = "%_IMPORT_GEOMETRY"

fg.insert_geometry_into_base_file(base_file_path, output_file_name, output_dir, geometry_string, placeholder=label)

# # make geometry files
# for j in range(0, 10, 1):

#     rlat20 = ilat20.create_sample("lat20")

#     file_content = "%------define lattice universes------\n"
#     file_content += rlat20.string()

#     base_file_path = "/home/aurja130/SERPENT_inputs/SERPENT_wiki_example/example_base.sss2base"
#     output_file_name = f"example_{j}.sss2inp"
#     output_dir = "/home/aurja130/SERPENT_inputs/SERPENT_wiki_example/perturbed_input_files/"
#     label = "%_IMPORT_GEOMETRY"

#     fg.insert_geometry_into_base_file(base_file_path, output_file_name, output_dir, file_content, placeholder=label)
