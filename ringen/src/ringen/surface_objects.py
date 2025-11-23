import numpy as np


class surf_sph:

    def __init__(self, surf_name, x0: float, y0: float, z0: float, r: float):
        """
        Initializes a real instance of an sph surface with the x, y, z co-ordinates of its center and its radius.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the center of the sphere.
            y0 (float): The y co-ordinate of the center of the sphere.
            z0 (float): The z co-ordinate of the center of the sphere.
            r (float): The radius of the sphere.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.y0 = y0
        self.z0 = z0
        self.r = r

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the sph surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} sph {self.x0:.{precision}f} {self.y0:.{precision}f} {self.z0:.{precision}f} {self.r:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_sph_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float, y0_mean: float, y0_sd: float, z0_mean: float, z0_sd: float, r_mean: float, r_sd: float):
        """
        Initializes an ideal version of an sph surface using the x, y, z co-ordinates of its center,
        its radius, and their associated uncertainties.

        Args:
            x0_mean (float): mean of the x co-ordinate of the center of the sphere.
            x0_sd (float): standard deviation in the the x co-ordinate of the center of the sphere.
            y0_mean (float): mean of the y co-ordinate of the center of the sphere.
            y0_sd (float): standard deviation in the the y co-ordinate of the center of the sphere.
            z0_mean (float): mean of the z co-ordinate of the center of the sphere.
            z0_sd (float): standard deviation in the the z co-ordinate of the center of the sphere.
            r_mean (float): mean of the radius of the sphere.
            r_sd (float): standard deviation in the radius of the sphere.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.z0_mean = z0_mean
        self.z0_sd = z0_sd
        self.r_mean = r_mean
        self.r_sd = r_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_sph:
        """
        Creates a single surf_sph instance by randomly sampling x0, y0, z0, and r
        from a normal distribution based on the descriptor's statistics.

        Args:
            surf_name: suface name.

        Returns: 
            surf_sph: A real instance of an sph surface.
        """
        # Sampling from normal distributions. loc is the mean, scale is the standard deviation
        if not uncertainties:
            x0 = self.x0_mean
            y0 = self.y0_mean
            z0 = self.z0_mean
            r = self.r_mean
        else:
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)
            r = np.random.normal(loc=self.r_mean, scale=self.r_sd)

        # Create and return a new surf_sph object
        return surf_sph(surf_name, x0, y0, z0, r)


class surf_px:

    def __init__(self, surf_name, x0: float):
        """
        Initializes a real instance of a px surface with its x co-ordinate.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the px surface.
        """
        self.surf_name = surf_name
        self.x0 = x0

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the px surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} px {self.x0:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_px_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float):
        """
        Initializes an ideal version of a px surface using its x co-ordinate and the associated uncertainty.

        Args:
            x0_mean (float): mean of the x co-ordinate of the px surface.
            x0_sd (float): standard deviation in the the x co-ordinate of the px surface.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_px:
        """
        Creates a single surf_px object by randomly sampling x0
        from a normal distribution based on the descriptor's statistics.

        Returns:
            surf_px: A real instance of a px surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)

        # Create and return a new surf_px object
        return surf_px(surf_name, x0)
    

class surf_py:

    def __init__(self, surf_name, y0: float):
        """
        Initializes a real instance of a py surface with its y co-ordinate.

        Args:
            surf_name: suface name.
            y0 (float): The y co-ordinate of the py surface.
        """
        self.surf_name = surf_name
        self.y0 = y0
    
    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the py surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} py {self.y0:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")    


class surf_py_descriptor:

    def __init__(self, y0_mean: float, y0_sd: float):
        """
        Initializes an ideal version of a py surface using its y co-ordinate and the associated uncertainty.

        Args:
            y0_mean (float): mean of the y co-ordinate of the py surface.
            y0_sd (float): standard deviation in the the y co-ordinate of the py surface.
        """

        self.y0_mean = y0_mean
        self.y0_sd = y0_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_py:
        """
        Creates a single surf_py object by randomly sampling y0
        from a normal distribution based on the descriptor's statistics.

        Returns:
            surf_py: A real instance of a py surface.
        """

        if not uncertainties:
            y0 = self.y0_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)

        # Create and return a new surf_py object
        return surf_py(surf_name, y0)
    

class surf_pz:

    def __init__(self, surf_name, z0: float):
        """
        Initializes a real instance of a pz surface with its z co-ordinate.

        Args:
            surf_name: suface name.
            z0 (float): The z co-ordinate of the pz surface.
        """
        self.surf_name = surf_name
        self.z0 = z0
    
    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the pz surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} pz {self.z0:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.") 


class surf_pz_descriptor:

    def __init__(self, z0_mean: float, z0_sd: float):
        """
        Initializes an ideal version of a pz surface using its z co-ordinate and the associated uncertainty.

        Args:
            z0_mean (float): mean of the z co-ordinate of the pz surface.
            z0_sd (float): standard deviation in the the z co-ordinate of the pz surface.
        """

        self.z0_mean = z0_mean
        self.z0_sd = z0_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_pz:
        """
        Creates a single surf_pz object by randomly sampling z0
        from a normal distribution based on the descriptor's statistics.

        Returns:
            surf_pz: A real instance of a pz surface.
        """

        if not uncertainties:
            z0 = self.z0_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)

        # Create and return a new surf_pz object
        return surf_pz(surf_name, z0)


class surf_cylx:

    def __init__(self, surf_name, y0: float, z0: float, r: float, x0: float = None, x1: float = None):
        """
        Initializes a real instance of a cylx surface.

        Args:
            surf_name: suface name.
            y0 (float): The y co-ordinate of the axis of the cylinder.
            z0 (float): The z co-ordinate of the axis of the cylinder.
            r (float): The radius of the cylinder.
            x0 (float): (optional) the x co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            x1 (float): (optional) the x co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """
        self.surf_name = surf_name
        self.y0 = y0
        self.z0 = z0
        self.r = r
        self.x0 = x0
        self.x1 = x1

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the cylx surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            if self.x0 is None or self.x1 is None:
                return f"surf {self.surf_name} cylx {self.y0:.{precision}f} {self.z0:.{precision}f} {self.r:.{precision}f}\n"
            else:
                return f"surf {self.surf_name} cylx {self.y0:.{precision}f} {self.z0:.{precision}f} {self.r:.{precision}f} {self.x0:.{precision}f} {self.x1:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.") 


class surf_cylx_descriptor:

    def __init__(self, y0_mean: float, y0_sd: float,
                 z0_mean: float, z0_sd: float,
                 r_mean: float, r_sd: float,
                 x0_mean: float = None, x0_sd: float = None,
                 x1_mean: float = None, x1_sd: float = None):
        """
        Initializes an ideal version of a cylx surface using its descriptive parameters and their associated uncertainties.

        Args:
            y0_mean (float): mean of the y co-ordinate of the axis of the cylinder.
            y0_sd (float): standard deviation in the the y co-ordinate of the axis of the cylinder.
            z0_mean (float): mean of the z co-ordinate of the axis of the cylinder.
            z0_sd (float): standard deviation in the the z co-ordinate of the axis of the cylinder.
            r_mean (float): mean of the radius of the cylinder.
            r_sd (float): standard deviation in the radius of the cylinder.
            x0_mean (float): (optional) mean of the x co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            x0_sd (float): (optional) standard deviation of the x co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            x1_mean (float): (optional) mean of the x co-ordinate of the top (numerically higher in value) surface of the cylinder.
            x1_sd (float): (optional) standard deviation of the x co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """

        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.z0_mean = z0_mean
        self.z0_sd = z0_sd
        self.r_mean = r_mean
        self.r_sd = r_sd
        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.x1_mean = x1_mean
        self.x1_sd = x1_sd

    def create_sample_surf(self, surf_name, uncertainties= True) -> surf_cylx:
        """
        Creates a single surf_cylx instance by randomly sampling y0, z0, r, and optionally
        x0 and x1 from normal distributions based on the descriptor's statistics.

        Args:
            surf_name: suface name.

        Returns:
            surf_cylx: A real instance of a cylx surface.
        """
        if not uncertainties:
            y0 = self.y0_mean
            z0 = self.z0_mean
            r = self.r_mean
            if self.x0_mean is None:
                x0 = None
            else:
                x0 = self.x0_mean
            if self.x1_mean is None:
                x1 = None
            else:
                x1 = self.x1_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)
            r = np.random.normal(loc=self.r_mean, scale=self.r_sd)
            if self.x0_mean is None or self.x0_sd is None:
                x0 = None
            else:
                x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            if self.x1_mean is None or self.x1_sd is None:
                x1 = None
            else:
                x1 = np.random.normal(loc=self.x1_mean, scale=self.x1_sd)

        # Create and return a new surf_cylx object
        if x0 is None or x1 is None:
            return surf_cylx(surf_name, y0, z0, r)
        else:
            return surf_cylx(surf_name, y0, z0, r, x0, x1)
        

class surf_cyly:

    def __init__(self, surf_name, x0: float, z0: float, r: float, y0: float = None, y1: float = None):
        """
        Initializes a real instance of an cyly surface.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the axis of the cylinder.
            z0 (float): The z co-ordinate of the axis of the cylinder.
            r (float): The radius of the cylinder.
            y0 (float): (optional) the y co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            y1 (float): (optional) the y co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.z0 = z0
        self.r = r
        self.y0 = y0
        self.y1 = y1
        
    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the cyly surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            if self.y0 is None or self.y1 is None:
                return f"surf {self.surf_name} cyly {self.x0:.{precision}f} {self.z0:.{precision}f} {self.r:.{precision}f}\n"
            else:
                return f"surf {self.surf_name} cyly {self.x0:.{precision}f} {self.z0:.{precision}f} {self.r:.{precision}f} {self.y0:.{precision}f} {self.y1:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_cyly_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 z0_mean: float, z0_sd: float,
                 r_mean: float, r_sd: float,
                 y0_mean: float = None, y0_sd: float = None,
                 y1_mean: float = None, y1_sd: float = None):
        """
        Initializes an ideal version of an cyly surface using its descriptive parameters and their associated uncertainties.

        Args:
            x0_mean (float): mean of the x co-ordinate of the axis of the cylinder.
            x0_sd (float): standard deviation in the the x co-ordinate of the axis of the cylinder.
            z0_mean (float): mean of the z co-ordinate of the axis of the cylinder.
            z0_sd (float): standard deviation in the the z co-ordinate of the axis of the cylinder.
            r_mean (float): mean of the radius of the cylinder.
            r_sd (float): standard deviation in the radius of the cylinder.
            y0_mean (float): (optional) mean of the y co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            y0_sd (float): (optional) standard deviation of the y co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            y1_mean (float): (optional) mean of the y co-ordinate of the top (numerically higher in value) surface of the cylinder.
            y1_sd (float): (optional) standard deviation of the y co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.z0_mean = z0_mean
        self.z0_sd = z0_sd
        self.r_mean = r_mean
        self.r_sd = r_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.y1_mean = y1_mean
        self.y1_sd = y1_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_cyly:
        """
        Creates a single surf_cyly instance by randomly sampling x0, z0, r, and optionally
        y0 and y1 from normal distributions based on the descriptor's statistics.

        Args:
            surf_name: suface name.

        Returns:
            surf_cyly: A real instance of a cyly surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            z0 = self.z0_mean
            r = self.r_mean
            if self.y0_mean is None:
                y0 = None
            else:
                y0 = self.y0_mean
            if self.y1_mean is None:
                y1 = None
            else:
                y1 = self.y1_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)
            r = np.random.normal(loc=self.r_mean, scale=self.r_sd)
            if self.y0_mean is None or self.y0_sd is None:
                y0 = None
            else:
                y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            if self.y1_mean is None or self.y1_sd is None:
                y1 = None
            else:
                y1 = np.random.normal(loc=self.y1_mean, scale=self.y1_sd)

        # Create and return a new surf_cyly object
        if y0 is None or y1 is None:
            return surf_cyly(surf_name, x0, z0, r)
        else:
            return surf_cyly(surf_name, x0, z0, r, y0, y1)
        

class surf_cylz:

    def __init__(self, surf_name, x0: float, y0: float, r: float, z0: float = None, z1: float = None):
        """
        Initializes a real instance of an cylz surface.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the axis of the cylinder.
            y0 (float): The y co-ordinate of the axis of the cylinder.
            r (float): The radius of the cylinder.
            z0 (float): (optional) the z co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            z1 (float): (optional) the z co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.y0 = y0
        self.r = r
        self.z0 = z0
        self.z1 = z1
        
    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the cylz surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            if self.z0 is None or self.z1 is None:
                return f"surf {self.surf_name} cylz {self.x0:.{precision}f} {self.y0:.{precision}f} {self.r:.{precision}f}\n"
            else:
                return f"surf {self.surf_name} cylz {self.x0:.{precision}f} {self.y0:.{precision}f} {self.r:.{precision}f} {self.z0:.{precision}f} {self.z1:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_cylz_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 y0_mean: float, y0_sd: float,
                 r_mean: float, r_sd: float,
                 z0_mean: float = None, z0_sd: float = None,
                 z1_mean: float = None, z1_sd: float = None):
        """
        Initializes an ideal version of an cylz surface using its descriptive parameters and their associated uncertainties.

        Args:
            x0_mean (float): mean of the x co-ordinate of the axis of the cylinder.
            x0_sd (float): standard deviation in the the x co-ordinate of the axis of the cylinder.
            y0_mean (float): mean of the y co-ordinate of the axis of the cylinder.
            y0_sd (float): standard deviation in the the y co-ordinate of the axis of the cylinder.
            r_mean (float): mean of the radius of the cylinder.
            r_sd (float): standard deviation in the radius of the cylinder.
            z0_mean (float): (optional) mean of the z co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            z0_sd (float): (optional) standard deviation of the z co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            z1_mean (float): (optional) mean of the z co-ordinate of the top (numerically higher in value) surface of the cylinder.
            z1_sd (float): (optional) standard deviation of the z co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.r_mean = r_mean
        self.r_sd = r_sd
        self.z0_mean = z0_mean
        self.z0_sd = z0_sd
        self.z1_mean = z1_mean
        self.z1_sd = z1_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_cylz:
        """
        Creates a single surf_cylz instance by randomly sampling x0, y0, r, and optionally
        z0 and z1 from normal distributions based on the descriptor's statistics.

        Args:
            surf_name: suface name.

        Returns:
            surf_cylz: A real instance of an cylz surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            y0 = self.y0_mean
            r = self.r_mean
            if self.z0_mean is None:
                z0 = None
            else:
                z0 = self.z0_mean
            if self.z1_mean is None:
                z1 = None
            else:
                z1 = self.z1_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            r = np.random.normal(loc=self.r_mean, scale=self.r_sd)
            if self.z0_mean is None or self.z0_sd is None:
                z0 = None
            else:
                z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)
            if self.z1_mean is None or self.z1_sd is None:
                z1 = None
            else:
                z1 = np.random.normal(loc=self.z1_mean, scale=self.z1_sd)

        # Create and return a new surf_cylz object
        if z0 is None or z1 is None:
            return surf_cylz(surf_name, x0, y0, r)
        else:
            return surf_cylz(surf_name, x0, y0, r, z0, z1)
        

class surf_cyl:

    def __init__(self, surf_name, x0: float, y0: float, r: float, z0: float = None, z1: float = None):
        """
        Initializes a real instance of an cyl surface.

        Args:
            surf_name (int): surface number.
            x0 (float): The x co-ordinate of the axis of the cylinder.
            y0 (float): The y co-ordinate of the axis of the cylinder.
            r (float): The radius of the cylinder.
            z0 (float): (optional) the z co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            z1 (float): (optional) the z co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.y0 = y0
        self.r = r
        self.z0 = z0
        self.z1 = z1

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the cyl surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            if self.z0 is None or self.z1 is None:
                return f"surf {self.surf_name} cyl {self.x0:.{precision}f} {self.y0:.{precision}f} {self.r:.{precision}f}\n"
            else:
                return f"surf {self.surf_name} cyl {self.x0:.{precision}f} {self.y0:.{precision}f} {self.r:.{precision}f} {self.z0:.{precision}f} {self.z1:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_cyl_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 y0_mean: float, y0_sd: float,
                 r_mean: float, r_sd: float,
                 z0_mean: float = None, z0_sd: float = None,
                 z1_mean: float = None, z1_sd: float = None):
        """
        Initializes an ideal version of an cyl surface using its descriptive parameters and their associated uncertainties.

        Args:
            x0_mean (float): mean of the x co-ordinate of the axis of the cylinder.
            x0_sd (float): standard deviation in the the x co-ordinate of the axis of the cylinder.
            y0_mean (float): mean of the y co-ordinate of the axis of the cylinder.
            y0_sd (float): standard deviation in the the y co-ordinate of the axis of the cylinder.
            r_mean (float): mean of the radius of the cylinder.
            r_sd (float): standard deviation in the radius of the cylinder.
            z0_mean (float): (optional) mean of the z co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            z0_sd (float): (optional) standard deviation of the z co-ordinate of the bottom (numerically lower in value) surface of the cylinder.
            z1_mean (float): (optional) mean of the z co-ordinate of the top (numerically higher in value) surface of the cylinder.
            z1_sd (float): (optional) standard deviation of the z co-ordinate of the top (numerically higher in value) surface of the cylinder.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.r_mean = r_mean
        self.r_sd = r_sd
        self.z0_mean = z0_mean
        self.z0_sd = z0_sd
        self.z1_mean = z1_mean
        self.z1_sd = z1_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_cyl:
        """
        Creates a single surf_cyl instance by randomly sampling x0, y0, r, and optionally
        z0 and z1 from normal distributions based on the descriptor's statistics.

        Args:
            surf_name: suface name.

        Returns:
            surf_cyl: A real instance of an cyl surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            y0 = self.y0_mean
            r = self.r_mean
            if self.z0_mean is None:
                z0 = None
            else:
                z0 = self.z0_mean
            if self.z1_mean is None:
                z1 = None
            else:
                z1 = self.z1_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            r = np.random.normal(loc=self.r_mean, scale=self.r_sd)
            if self.z0_mean is None or self.z0_sd is None:
                z0 = None
            else:
                z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)
            if self.z1_mean is None or self.z1_sd is None:
                z1 = None
            else:
                z1 = np.random.normal(loc=self.z1_mean, scale=self.z1_sd)

        # Create and return a new surf_cyl object
        if z0 is None or z1 is None:
            return surf_cyl(surf_name, x0, y0, r)
        else:
            return surf_cyl(surf_name, x0, y0, r, z0, z1)


class surf_cuboid:

    def __init__(self, surf_name, x0: float, x1: float, y0: float, y1: float, z0: float, z1: float):
        """
        Initializes a real instance of a cuboid surface with its descriptive parameters.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the starting (numerically lower in value) point of the cuboid along the x axis.
            x1 (float): The x co-ordinate of the ending (numerically higher in value) point of the cuboid along the x axis.
            y0 (float): The y co-ordinate of the starting (numerically lower in value) point of the cuboid along the y axis.
            y1 (float): The y co-ordinate of the ending (numerically higher in value) point of the cuboid along the y axis.
            z0 (float): The z co-ordinate of the starting (numerically lower in value) point of the cuboid along the z axis.
            z1 (float): The z co-ordinate of the ending (numerically higher in value) point of the cuboid along the z axis.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.x1 = x1
        self.y0 = y0
        self.y1 = y1
        self.z0 = z0
        self.z1 = z1

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the cuboid surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} cuboid {self.x0:.{precision}f} {self.x1:.{precision}f} {self.y0:.{precision}f} {self.y1:.{precision}f} {self.z0:.{precision}f} {self.z1:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_cuboid_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 x1_mean: float, x1_sd: float,
                 y0_mean: float, y0_sd: float,
                 y1_mean: float, y1_sd: float,
                 z0_mean: float, z0_sd: float,
                 z1_mean: float, z1_sd: float):
        """
        Initializes an ideal version of a cuboid surface using its descriptive parameters and the associated uncertainty.

        Args:
            x0_mean (float): mean of the x co-ordinate of the starting (numerically lower in value) point of the cuboid along the x axis.
            x0_sd (float): standard deviation in the the x co-ordinate of the starting (numerically lower in value) point of the cuboid along the x axis.
            x1_mean (float): mean of the x co-ordinate of the ending (numerically higher in value) point of the cuboid along the x axis.
            x1_sd (float): standard deviation in the the x co-ordinate of the ending (numerically higher in value) point of the cuboid along the x axis.
            y0_mean (float): mean of the y co-ordinate of the starting (numerically lower in value) point of the cuboid along the y axis.
            y0_sd (float): standard deviation in the the y co-ordinate of the starting (numerically lower in value) point of the cuboid along the y axis.
            y1_mean (float): mean of the y co-ordinate of the ending (numerically higher in value) point of the cuboid along the y axis.
            y1_sd (float): standard deviation in the the y co-ordinate of the ending (numerically higher in value) point of the cuboid along the y axis.
            z0_mean (float): mean of the z co-ordinate of the starting (numerically lower in value) point of the cuboid along the z axis.
            z0_sd (float): standard deviation in the the z co-ordinate of the starting (numerically lower in value) point of the cuboid along the z axis.
            z1_mean (float): mean of the z co-ordinate of the ending (numerically higher in value) point of the cuboid along the z axis.
            z1_sd (float): standard deviation in the the z co-ordinate of the ending (numerically higher in value) point of the cuboid along the z axis.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.x1_mean = x1_mean
        self.x1_sd = x1_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.y1_mean = y1_mean
        self.y1_sd = y1_sd
        self.z0_mean = z0_mean
        self.z0_sd = z0_sd
        self.z1_mean = z1_mean
        self.z1_sd = z1_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_cuboid:
        """
        Creates a single surf_cuboid object by randomly sampling x0, x1, y0, y1, z0, and z1
        from normal distributions based on the descriptor's statistics.

        Returns:
            surf_cuboid: A real instance of a cuboid surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            x1 = self.x1_mean
            y0 = self.y0_mean
            y1 = self.y1_mean
            z0 = self.z0_mean
            z1 = self.z1_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            x1 = np.random.normal(loc=self.x1_mean, scale=self.x1_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            y1 = np.random.normal(loc=self.y1_mean, scale=self.y1_sd)
            z0 = np.random.normal(loc=self.z0_mean, scale=self.z0_sd)
            z1 = np.random.normal(loc=self.z1_mean, scale=self.z1_sd)

        # Create and return a new surf_px object
        return surf_cuboid(surf_name, x0, x1, y0, y1, z0, z1)
    

class surf_rect:

    def __init__(self, surf_name, x0: float, x1: float, y0: float, y1: float):
        """
        Initializes a real instance of a rect surface with its descriptive parameters.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the starting (numerically lower in value) point of the rect surface along the x axis.
            x1 (float): The x co-ordinate of the ending (numerically higher in value) point of the rect surface along the x axis.
            y0 (float): The y co-ordinate of the starting (numerically lower in value) point of the rect surface along the y axis.
            y1 (float): The y co-ordinate of the ending (numerically higher in value) point of the rect surface along the y axis.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.x1 = x1
        self.y0 = y0
        self.y1 = y1

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the rect surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} rect {self.x0:.{precision}f} {self.x1:.{precision}f} {self.y0:.{precision}f} {self.y1:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_rect_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 x1_mean: float, x1_sd: float,
                 y0_mean: float, y0_sd: float,
                 y1_mean: float, y1_sd: float):
        """
        Initializes an ideal version of a rect surface using its descriptive parameters and the associated uncertainties.

        Args:
            x0_mean (float): mean of the x co-ordinate of the starting (numerically lower in value) point of the rect surface along the x axis.
            x0_sd (float): standard deviation in the the x co-ordinate of the starting (numerically lower in value) point of the rect surface along the x axis.
            x1_mean (float): mean of the x co-ordinate of the ending (numerically higher in value) point of the rect surface along the x axis.
            x1_sd (float): standard deviation in the the x co-ordinate of the ending (numerically higher in value) point of the rect surface along the x axis.
            y0_mean (float): mean of the y co-ordinate of the starting (numerically lower in value) point of the rect surface along the y axis.
            y0_sd (float): standard deviation in the the y co-ordinate of the starting (numerically lower in value) point of the rect surface along the y axis.
            y1_mean (float): mean of the y co-ordinate of the ending (numerically higher in value) point of the rect surface along the y axis.
            y1_sd (float): standard deviation in the the y co-ordinate of the ending (numerically higher in value) point of the rect surface along the y axis.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.x1_mean = x1_mean
        self.x1_sd = x1_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.y1_mean = y1_mean
        self.y1_sd = y1_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_rect:
        """
        Creates a single surf_rect object by randomly sampling x0, x1, y0, y1
        from normal distributions based on the descriptor's statistics.

        Returns:
            surf_rect: A real instance of a rect surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            x1 = self.x1_mean
            y0 = self.y0_mean
            y1 = self.y1_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            x1 = np.random.normal(loc=self.x1_mean, scale=self.x1_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            y1 = np.random.normal(loc=self.y1_mean, scale=self.y1_sd)

        # Create and return a new surf_px object
        return surf_rect(surf_name, x0, x1, y0, y1)
    

class surf_hexxc:

    def __init__(self, surf_name, x0: float, y0: float, d: float):
        """
        Initializes a real instance of a hexxc surface with its descriptive parameters.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the center point of the hexxc surface along the x axis.
            y0 (float): The y co-ordinate of the center point of the hexxc surface along the y axis.
            d (float): The half-width of the hexxc surface.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.y0 = y0
        self.d = d

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the hexxc surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} hexxc {self.x0:.{precision}f} {self.y0:.{precision}f} {self.d:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_hexxc_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 y0_mean: float, y0_sd: float,
                 d_mean: float, d_sd: float):
        """
        Initializes an ideal version of a hexxc surface using its x co-ordinate and the associated uncertainty.

        Args:
            x0_mean (float): mean of the x co-ordinate of the starting (numerically lower in value) point of the hexxc surface along the x axis.
            x0_sd (float): standard deviation in the the x co-ordinate of the starting (numerically lower in value) point of the hexxc surface along the x axis.
            y0_mean (float): mean of the y co-ordinate of the starting (numerically lower in value) point of the hexxc surface along the y axis.
            y0_sd (float): standard deviation in the the y co-ordinate of the starting (numerically lower in value) point of the hexxc surface along the y axis.
            d_mean (float): mean of the half-width of the hexxc surface.
            d_sd (float): standard deviation in the the half-width of the hexxc surface.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.d_mean = d_mean
        self.d_sd = d_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_hexxc:
        """
        Creates a single surf_hexxc object by randomly sampling x0, y0, and d
        from normal distributions based on the descriptor's statistics.

        Returns:
            surf_hexxc: A real instance of a hexxc surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            y0 = self.y0_mean
            d = self.d_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            d = np.random.normal(loc=self.d_mean, scale=self.d_sd)

        # Create and return a new surf_hexxc object
        return surf_hexxc(surf_name, x0, y0, d)
    

class surf_hexyc:

    def __init__(self, surf_name, x0: float, y0: float, d: float):
        """
        Initializes a real instance of a hexyc surface with its descriptive parameters.

        Args:
            surf_name: suface name.
            x0 (float): The x co-ordinate of the center point of the hexyc surface along the x axis.
            y0 (float): The y co-ordinate of the center point of the hexyc surface along the y axis.
            d (float): The half-width of the hexyc surface.
        """
        self.surf_name = surf_name
        self.x0 = x0
        self.y0 = y0
        self.d = d

    def string_surf(self, format: str = 'SERPENT', precision: int = 5):
        """
        Returns a string representation of the hexyc surface according to the specified format.

        Args:
            format (str): (optional) 'SERPENT' (default) or 'MCNP'.
            precision (int): (optional) Number of digits after the decimal point. Default is 5.
        """
        if format == 'SERPENT':
            return f"surf {self.surf_name} hexyc {self.x0:.{precision}f} {self.y0:.{precision}f} {self.d:.{precision}f}\n"
        elif format == 'MCNP':
            raise Exception("MCNP syntax has not been implemented yet.")
        else:
            raise ValueError(f"Unsupported format: {format}. Supported formats are 'SERPENT' and 'MCNP'.")


class surf_hexyc_descriptor:

    def __init__(self, x0_mean: float, x0_sd: float,
                 y0_mean: float, y0_sd: float,
                 d_mean: float, d_sd: float):
        """
        Initializes an ideal version of a hexyc surface using its x co-ordinate and the associated uncertainty.

        Args:
            x0_mean (float): mean of the x co-ordinate of the starting (numerically lower in value) point of the hexyc surface along the x axis.
            x0_sd (float): standard deviation in the the x co-ordinate of the starting (numerically lower in value) point of the hexyc surface along the x axis.
            y0_mean (float): mean of the y co-ordinate of the starting (numerically lower in value) point of the hexyc surface along the y axis.
            y0_sd (float): standard deviation in the the y co-ordinate of the starting (numerically lower in value) point of the hexyc surface along the y axis.
            d_mean (float): mean of the half-width of the hexyc surface.
            d_sd (float): standard deviation in the the half-width of the hexyc surface.
        """

        self.x0_mean = x0_mean
        self.x0_sd = x0_sd
        self.y0_mean = y0_mean
        self.y0_sd = y0_sd
        self.d_mean = d_mean
        self.d_sd = d_sd

    def create_sample_surf(self, surf_name, uncertainties=True) -> surf_hexyc:
        """
        Creates a single surf_hexyc object by randomly sampling x0, y0, and d
        from normal distributions based on the descriptor's statistics.

        Returns:
            surf_hexyc: A real instance of a hexyc surface.
        """

        if not uncertainties:
            x0 = self.x0_mean
            y0 = self.y0_mean
            d = self.d_mean
        else:
            # Sampling from normal distributions. loc is the mean, scale is the standard deviation
            x0 = np.random.normal(loc=self.x0_mean, scale=self.x0_sd)
            y0 = np.random.normal(loc=self.y0_mean, scale=self.y0_sd)
            d = np.random.normal(loc=self.d_mean, scale=self.d_sd)

        # Create and return a new surf_hexyc object
        return surf_hexyc(surf_name, x0, y0, d)