import numpy as np
import ringen.surface_objects as so
import ringen.file_generator as fg

# make necessary surfaces

sph_type_1 = so.surf_sph_descriptor(0, 0.01, 0, 0.01, 0, 0.01, 10, 0.01)
px_type_1 = so.surf_px_descriptor(0, 0.01)
py_type_1 = so.surf_py_descriptor(0, 0.01)
pz_type_1 = so.surf_pz_descriptor(0, 0.01)
cylx_type_1 = so.surf_cylx_descriptor(0, 0.01, 0, 0.01, 5, 0.01, -100, 0.01, 100, 0.01)
cyly_type_1 = so.surf_cyly_descriptor(0, 0.01, 0, 0.01, 5, 0.01, -100, 0.01, 100, 0.01)
cylz_type_1 = so.surf_cylz_descriptor(0, 0.01, 0, 0.01, 5, 0.01, -100, 0.01, 100, 0.01)
cyl_type_1 = so.surf_cyl_descriptor(0, 0.01, 0, 0.01, 5, 0.01, -100, 0.01, 100, 0.01)
cuboid_type_1 = so.surf_cuboid_descriptor(0, 0.01, 500, 0.01, 0, 0.01, 300, 0.01, 0, 0.01, 200, 0.01)
rect_type_1 = so.surf_rect_descriptor(0, 0.01, 500, 0.01, 0, 0.01, 300, 0.01)
hexxc_type_1 = so.surf_hexyc_descriptor(0, 0.01, 0, 0.01, 5, 0.01)
hexyc_type_1 = so.surf_hexyc_descriptor(0, 0.01, 0, 0.01, 5, 0.01)

# make necessary cells, pins, lattices, etc.

# make geometry files
for j in range(0, 10, 1):
    # initial surface number (this evolves as more and more surfaces are generated)
    surface_number = 1

    # list of surfaces
    surface_list = []

    # Create surfaces
    surface_list.append(sph_type_1.create_sample_surf('S1'))
    surface_list.append(px_type_1.create_sample_surf('S2'))
    surface_list.append(py_type_1.create_sample_surf('S3'))
    surface_list.append(pz_type_1.create_sample_surf('S4'))
    surface_list.append(cylx_type_1.create_sample_surf('S5'))
    surface_list.append(cyly_type_1.create_sample_surf('S6'))
    surface_list.append(cylz_type_1.create_sample_surf('S7'))
    surface_list.append(cyl_type_1.create_sample_surf('S8'))
    surface_list.append(cuboid_type_1.create_sample_surf('S9'))
    surface_list.append(rect_type_1.create_sample_surf('S10'))
    surface_list.append(hexxc_type_1.create_sample_surf('S11'))
    surface_list.append(hexyc_type_1.create_sample_surf('S12'))

    file_name = f"geom_{j}.txt"
    file_content = "%------define surfaces------\n"
    for surface in surface_list:
        file_content += surface.string_surf(format='SERPENT', precision=6)
    output_directory = "/home/aurja130/SERPENT_inputs/random_experiments/surfaces/"

    fg.create_geom_file(output_directory, file_name, file_content)

# # insert geometry files into base file
# for i in range(0, 10, 1):
#     base_file_path = "/home/aurja130/SERPENT_inputs/a_box/a_box_base.txt"
#     geometry_file_path = f"/home/aurja130/SERPENT_inputs/a_box/perturbed_geoms/geom_{i}.txt"
#     output_file_name = f"a_box_{i}.txt"
#     output_dir = "/home/aurja130/SERPENT_inputs/a_box/perturbed_input_files/"
#     placeholder = "%_IMPORT_GEOMETRY"

#     fg.insert_geom_file_into_base_file(base_file_path, geometry_file_path, output_file_name, output_dir, placeholder)
