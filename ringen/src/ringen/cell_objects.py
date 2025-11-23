from typing import Optional
from ringen import universe_objects as uo

class cell:
    def __init__(self, cell_name, belongs_to, material, SURF: Optional[list] = None, SURF_directions: Optional[list] = None, SURF_string: Optional[str] = None, x0: float = 0, y0: float = 0):
        """
        Initializes a cell object.
        Args:
            cell_name (str): Name of the cell.
            belongs_to (str): Universe the cell belongs to.
            material (str): Material the cell is made of.
            SURF (list): List of surfaces.
            SURF_directions (list): List of surface directions.
            SURF_string (str, optional): Direct string representation of the surfaces. If provided, it overrides SURF and SURF_directions.
            x0 (float, optional): X-coordinate of the cell's origin (default is 0). Exercise extreme caution when manually setting this value.
            y0 (float, optional): Y-coordinate of the cell's origin (default is 0). Exercise extreme caution when manually setting this value.
        """
        self.cell_name = cell_name
        self.belongs_to = belongs_to
        self.material = material
        self.SURF = SURF
        self.SURF_directions = SURF_directions
        self.x0 = x0
        self.y0 = y0

        if SURF_string is not None:
            self.SURF_string = SURF_string
        else:
            SURF_string = ''
            for surface, direction in zip(self.SURF, self.SURF_directions):
                SURF_string += f"{direction}{surface.surf_name} "
        self.SURF_string = SURF_string

    def string_cell(self, format: str = 'SERPENT') -> str:
        """
        Returns a string representation of the cell according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
        """
        if format == 'SERPENT':
            if isinstance(self.material, uo.uni_pin) or isinstance(self.material, uo.uni_lat_sq):
                return f"cell {self.cell_name} {self.belongs_to} fill {self.material.uni_name} {self.SURF_string}\n"
            else:
                return f"cell {self.cell_name} {self.belongs_to} {self.material} {self.SURF_string}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")