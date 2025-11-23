import numpy as np

class Lattice:

    def __init__(self, Nx, Ny, x0, y0, pitch_mean, pitch_sd):
        """
        Initializes a lattice object.

        Args:
            Nx (int): Number of universes in the x-direction.
            Ny (int): Number of universes in the y-direction.
            x0 (float): X-coordinate of the bottom-left corner of the lattice.
            y0 (float): Y-coordinate of the bottom-left corner of the lattice.
            pitch_mean (float): Mean pitch size between universes.
            pitch_sd (float): Standard deviation of the pitch size.
        """
        self.Nx = Nx
        self.Ny = Ny
        self.x0 = x0
        self.y0 = y0
        self.pitch_mean = pitch_mean
        self.pitch_sd = pitch_sd

    def generate_surface_arguments(self):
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
            universe_centers_sd = self.pitch_sd / np.sqrt(2)
            universe_centers_x = np.random.normal(loc=universe_centers_x_mean, scale=universe_centers_sd)
            universe_centers_y = np.random.normal(loc=universe_centers_y_mean, scale=universe_centers_sd)

            # # 2.3. Calculate the positions of all the vertical and horizontal edges of the cells

            cell_left_edges = universe_centers_x - (self.pitch_mean / 2.0)         # it is logically sound to place the edges half-pitch apart from the centers, because
            cell_right_edges = universe_centers_x + (self.pitch_mean / 2.0)        # FIRSTLY, the randomly sampled cell centers are directly broadcasted to be the centers of the universes that fill the cells. 
            cell_bottom_edges = universe_centers_y - (self.pitch_mean / 2.0)       # The universe centers are not implicitly defined by the edges. So the universes are still positioned independently and randomly.
            cell_top_edges = universe_centers_y + (self.pitch_mean / 2.0)          # SECONDLY, each cell is defined using complimentary reference to all the cells defined earlier to remove overlap issues.
                                                                                   # so it does not matter where the edges of the surfaces are, they 'eat into' or get 'eaten into' by other cells anyway.   
            
            return universe_centers_x, universe_centers_y, cell_left_edges, cell_right_edges, cell_bottom_edges, cell_top_edges



my_lattice = Lattice(Nx=3, Ny=3, x0=0.0, y0=0.0, pitch_mean=1.0, pitch_sd=0.01)

universe_centers_x, universe_centers_y, cell_left_edges, cell_right_edges, cell_bottom_edges, cell_top_edges = my_lattice.generate_surface_arguments()

print("Universe Centers X:\n", universe_centers_x)
print("Universe Centers Y:\n", universe_centers_y)
print("Cell Left Edges:\n", cell_left_edges)
print("Cell Right Edges:\n", cell_right_edges)
print("Cell Bottom Edges:\n", cell_bottom_edges)
print("Cell Top Edges:\n", cell_top_edges)