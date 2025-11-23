import numpy as np
from typing import List, Tuple
import ringen.surface_objects as so
import ringen.cell_objects as co

class uni_pin:

    def __init__(self, uni_name, material_list, radius_list, x0: float = 0, y0: float = 0):
        """
        Initializes a real instance of a pin universe with its descriptive parameters.

        Args:
            uni_name: name of the universe.
            material_list: list of materials.
            radius_list: corresponding list of radii. This list is expected to be 1 less in length than material_list.
        """
        self.uni_name = uni_name
        self.material_list = material_list
        self.radius_list = radius_list
        self.x0 = x0
        self.y0 = y0

    def string(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the pin universe according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            pin_string = f"nest {self.uni_name}\n"
            for i in range(len(self.material_list) - 1):
                pin_string += f"{self.material_list[i]} cylz {self.x0} {self.y0} {self.radius_list[i]:.{precision}f}\n"
            pin_string += f"{self.material_list[-1]}\n"
            return f"%-----pin {self.uni_name}------\n" + pin_string
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class uni_pin_descriptor:

    def __init__(self, material_list: list, radius_list: list, radius_uncertainty_list: list, x0: float = 0, y0: float = 0):
        """
        Initializes an ideal version of a pin universe using its material and radius information.

        Args:
            material_list (list): List of materials for the pin. This list is expected to be 1 more in length than radius_list.
            radius_list (list): List of corresponding radii for the pin. The radii should be in ascending order, with the first radius being the innermost.
            radius_uncertainty_list (list): List of corresponding radius uncertainties for the pin.
            x0 (float): X-coordinate of the pin's origin.
            y0 (float): Y-coordinate of the pin's origin.
        """
        if len(material_list) != len(radius_list) + 1:
            raise ValueError("material_list must be 1 more in length than radius_list.")
        else:
            self.material_list = material_list
        if radius_list != sorted(radius_list):
            raise ValueError("radius_list must be in ascending order.")
        else:
            self.radius_list = radius_list
        self.radius_uncertainty_list = radius_uncertainty_list
        self.x0 = x0
        self.y0 = y0

    def create_sample(self, uni_name, uncertainties=True) -> uni_pin:
        """
        Creates a single uni_pin object by using the descriptor's material and radius information.

        Args:
            uni_name: Name of the universe to be created.

        Returns:
            uni_pin: A real instance of a pin universe.
        """

        if not uncertainties:
            return uni_pin(uni_name, self.material_list, self.radius_list, self.x0, self.y0)
        else:
            # sample the radius values from normal distributions based on the descriptor's statistics
            sampled_radius_list = [
                np.random.normal(loc=radius, scale=uncertainty)
                for radius, uncertainty in zip(self.radius_list, self.radius_uncertainty_list)
            ]
            return uni_pin(uni_name, self.material_list, sampled_radius_list, self.x0, self.y0)


class uni_lat_sq:

    def __init__(self, uni_name: str, 
                 x0: float, y0: float, 
                 Nx: int, Ny: int, pitch: float, 
                 constituent_surfaces: List,
                 constituent_cells: List,
                 filling_universes: List):
        """
        Initializes a lattice universe with its descriptive parameters.

        Args:
            uni_name (str): Name of the universe.
            x0 (float): x-coordinate of the lattice center.
            y0 (float): y-coordinate of the lattice center.
            Nx (int): Number of universes along the x-axis.
            Ny (int): Number of universes along the y-axis.
            pitch (float): Distance between centers of adjacent universes.
            constituent_surfaces (List): List of surfaces that define the lattice.
                                      Real surfaces, in the form of surf_* objects, should be provided.
            constituent_cells (List): List of cells that define the lattice.
            filling_universes (list): List of universes to fill the lattice with.
                                      Real universes, in the form of uni_* objects, should be provided.
        """
        self.lat_type = 1 # square lattice in SERPENT is type 1

        self.uni_name = uni_name
        self.x0 = x0
        self.y0 = y0
        self.Nx = Nx
        self.Ny = Ny
        self.pitch = pitch
        self.constituent_surfaces = constituent_surfaces
        self.constituent_cells = constituent_cells
        self.filling_universes = filling_universes
    
    
    def string_as_lattice(self, format: str = 'SERPENT', precision: int = 5) -> str:
        """
        Returns a lattice representation of the lattice universe according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            lattice_string = f"%-----lattice {self.uni_name} as lattice------\n"
            lattice_string += f"lat {self.uni_name} {self.lat_type} {self.x0:.{precision}f} {self.y0:.{precision}f} {self.Nx} {self.Ny} {self.pitch:.{precision}f}\n"
            for i in range(self.Ny):
                for j in range(self.Nx):
                    lattice_string += f"{self.filling_universes[i * self.Nx + j].uni_name} "
                lattice_string += "\n"
            return lattice_string
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


    def string(self, format: str = 'SERPENT', precision: int = 5) -> str:
        """
        Returns a string representation of the lattice universe according to the specified format.

        Args:
            belongs_to (str): Identifier for the parent universe.
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """

        if format == 'SERPENT':
            lattice_string = f"%-----lattice {self.uni_name} as constituents------\n"
            lattice_string += f"%-----universes filling lattice {self.uni_name}------\n"
            for universe in self.filling_universes:
                universe_string = universe.string(format=format, precision=precision)
                lattice_string += universe_string
            
            lattice_string += f"%-----surfaces defining the grid of lattice {self.uni_name}------\n"
            for surface in self.constituent_surfaces:
                lattice_string += surface.string_surf(format=format, precision=precision)
            
            lattice_string += f"%-----cells defining the grid of lattice {self.uni_name}------\n"
            for cell in self.constituent_cells:
                lattice_string += cell.string_cell(format=format)
            
            return lattice_string + "\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")
        

class uni_lat_sq_descriptor:

    def __init__(self, x0: float, y0: float, 
                 Nx: int, Ny: int, 
                 pitch_mean: float, pitch_sd: float,
                 filling_universe_descriptors: List,
                 outside_material):
        """
        Initializes an ideal version of a square lattice universe using its parameters.

        Args:
            x0 (float): x-coordinate of the lattice center.
            y0 (float): y-coordinate of the lattice center.
            Nx (int): Number of universes along the x-axis.
            Ny (int): Number of universes along the y-axis.
            pitch_mean (float): Mean pitch of the lattice.
            pitch_sd (float): Standard deviation of the pitch.
            filling_universe_descriptors (List): List of universe descriptors to fill the lattice with.
                                                 Ideal universes, in the form of uni_*_descriptor objects, should be provided.
            outside_material (Material): Material filling the outside area of and the gaps within the lattice.

        Raises:
            ValueError: If Nx or Ny are not positive integers, or if pitch_mean is not positive.
        """
        self.lat_type = 1  # square lattice in SERPENT is type 1

        self.x0 = x0
        self.y0 = y0
        if not isinstance(Nx, int) or Nx <= 0:
            raise ValueError("Nx (universes along x-axis) must be a positive integer.")
        else:
            self.Nx = Nx
        if not isinstance(Ny, int) or Ny <= 0:
            raise ValueError("Ny (universes along y-axis) must be a positive integer.")
        else:
            self.Ny = Ny
        if pitch_mean <= 0:
            raise ValueError("Pitch mean must be a positive number, as it defines dimensions.")
        else:
            self.pitch_mean = pitch_mean
        if pitch_sd < 0:
            raise ValueError("Pitch standard deviation (pitch_sd) cannot be negative.")
        else:
            self.pitch_sd = pitch_sd
        self.filling_universe_descriptors = filling_universe_descriptors
        self.outside_material = outside_material


    def create_sample(self, sample_lat_name, uncertainties=True) -> uni_lat_sq:
        """
        Creates a single uni_lat_sq object by using the descriptor's parameters.

        Args:
            sample_lat_name: Name of the universe to be created.

        Returns:
            uni_lat_sq: A real instance of a square lattice universe.
        """

        def generate_surface_arguments(self, uncertainties=True):
            # 2.1 Calculate the ideal center positions of the universes in the lattice.
            # 2.1.1 Sample the ideal center-to-center (c2c) size of the lattice (NOT edge-to-edge size)
            ideal_total_lattice_width_c2c = (self.Nx - 1) * self.pitch_mean
            ideal_total_lattice_height_c2c = (self.Ny - 1) * self.pitch_mean

            # 2.1.2 Determine the ideal center position of the starting (bottom-left) universe
            ideal_x_start = self.x0 - (ideal_total_lattice_width_c2c / 2.0)
            ideal_y_start = self.y0 - (ideal_total_lattice_height_c2c / 2.0)

            # 2.1.3 Calculate the center positions of all universes in the lattice
            universe_centers_x_mean = np.zeros((self.Nx, self.Ny))
            universe_centers_y_mean = np.zeros((self.Nx, self.Ny))

            # row-major order
            for i in range(self.Ny):
                current_y = ideal_y_start + (i * self.pitch_mean)
                for j in range(self.Nx):
                    current_x = ideal_x_start + (j * self.pitch_mean)
                    universe_centers_x_mean[i, j] = current_x
                    universe_centers_y_mean[i, j] = current_y

            # 2.2 Calculate the actual center positions of the universes in the lattice.
            if not uncertainties:
                universe_centers_x = universe_centers_x_mean
                universe_centers_y = universe_centers_y_mean
            else:
                universe_centers_sd = self.pitch_sd / np.sqrt(2)
                universe_centers_x = np.random.normal(loc=universe_centers_x_mean, scale=universe_centers_sd)
                universe_centers_y = np.random.normal(loc=universe_centers_y_mean, scale=universe_centers_sd)

            # # 2.3. Calculate the positions of all the vertical and horizontal edges of the cells

            cell_left_edges = universe_centers_x_mean - (self.pitch_mean / 2.0)         # it is logically sound to place the edges half-pitch apart from the centers, because
            cell_right_edges = universe_centers_x_mean + (self.pitch_mean / 2.0)        # FIRSTLY, the randomly sampled cell centers are directly broadcasted to be the centers of the universes that fill the cells. 
            cell_bottom_edges = universe_centers_y_mean - (self.pitch_mean / 2.0)       # The universe centers are not implicitly defined by the edges. So the universes are still positioned independently and randomly.
            cell_top_edges = universe_centers_y_mean + (self.pitch_mean / 2.0)          # SECONDLY, each cell is defined using complimentary reference to all the cells defined earlier to remove overlap issues.
                                                                                   # so it does not matter where the edges of the surfaces are, they 'eat into' or get 'eaten into' by other cells anyway.   
            
            return universe_centers_x, universe_centers_y, cell_left_edges, cell_right_edges, cell_bottom_edges, cell_top_edges

        # 2.5. Generate the positional arguments for each rect surface
        universe_centers_x, universe_centers_y, cell_left_edges, cell_right_edges, cell_bottom_edges, cell_top_edges = generate_surface_arguments(self, uncertainties=uncertainties)

        # 2.6. Construct the surfaces for each cell
        universe_centers = []
        universe_surfaces = []

        # Iterate through rows (y-axis) from bottom to top
        for i in range(self.Ny):
            # Iterate through columns (x-axis) from left to right
            for j in range(self.Nx):
                # Define the boundaries of the current universe
                current_y_min = cell_bottom_edges[i, j]
                current_y_max = cell_top_edges[i, j]
                current_x_min = cell_left_edges[i, j]
                current_x_max = cell_right_edges[i, j]

                universe_surfaces.append(so.surf_rect('placeholder',
                                                        current_x_min, current_x_max,
                                                        current_y_min, current_y_max))
                
                # Define the center of the current universe
                universe_centers.append((universe_centers_x[i, j], universe_centers_y[i, j]))

        # rename the surfaces to keep track of them
        for i in range(len(universe_surfaces)):
            universe_surfaces[i].surf_name = f"{sample_lat_name}_s{i}"

        # 2.7. Construct the cells for each universe and fill it with a real sample of the universe
        universe_cells = []
        filling_universes = []

        for i in range(len(universe_surfaces)):
            cell_x0 = universe_centers[i][0]
            cell_y0 = universe_centers[i][1]

            uni_descriptor = self.filling_universe_descriptors[i]
            uni_descriptor.x0 = cell_x0
            uni_descriptor.y0 = cell_y0

            if isinstance(uni_descriptor, uni_pin_descriptor):
                filling_universes.append(uni_descriptor.create_sample(f"{sample_lat_name}_p{i}", uncertainties=uncertainties))
            elif isinstance(uni_descriptor, uni_lat_sq_descriptor):
                filling_universes.append(uni_descriptor.create_sample(f"{sample_lat_name}_l{i}", uncertainties=uncertainties))
            else:
                raise ValueError(f"Unsupported universe descriptor type: {type(uni_descriptor)}. "
                                 "Expected uni_pin_descriptor or uni_lat_sq_descriptor.")
            
            cell_surf_string = f"-{universe_surfaces[i].surf_name} "

            universe_cells.append(co.cell(cell_name=f'{sample_lat_name}_c{i}',
                                            belongs_to=sample_lat_name,
                                            material=filling_universes[i],
                                            SURF_string=cell_surf_string,
                                            x0=cell_x0,
                                            y0=cell_y0))

        # create the outside cell
        outside_cell_surf_string = ''
        for i in range(len(universe_cells)):
            outside_cell_surf_string += f"#{universe_cells[i].cell_name} "

        universe_cells.append(co.cell(cell_name=f'{sample_lat_name}_cOUT',
                                        belongs_to=sample_lat_name,
                                        material=self.outside_material,
                                        SURF_string=outside_cell_surf_string))

        # 3. Return the constructed universe
        return uni_lat_sq(sample_lat_name, self.x0, self.y0, self.Nx, self.Ny, self.pitch_mean, universe_surfaces, universe_cells, filling_universes)