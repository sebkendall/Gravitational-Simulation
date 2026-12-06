"""
Particle model for gravitational N-body simulations.

Each particle represents a massive body with a position,
velocity, mass and gravitational parameter.
"""

import numpy as np


class Particle:
    """
    Represents a massive body in a gravitational simulation.

    Parameters
    ----------
    name : str
        Name identifying the body.
    mass : float
        Mass in kilograms.
    gravitational_parameter : float
        Gravitational parameter (GM) in m^3/s^2.
    position : array-like
        Initial three-dimensional position in metres.
    velocity : array-like
        Initial three-dimensional velocity in m/s.

    Notes
    -----
    The mass and gravitational parameter should be physically
    consistent, with GM approximately equal to G multiplied by mass.

    Attributes
    ----------
    acceleration : numpy.ndarray
        Current acceleration in m/s^2, initially zero.
    """

    def __init__(
        self,
        name,
        mass,
        gravitational_parameter,
        position,
        velocity
    ):

        # Validate the body name
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Particle name must be a non-empty string.")

        self.name = name.strip()

        # Validate mass and gravitational parameter
        try:
            self.mass = float(mass)
            self.gravitational_parameter = float(
                gravitational_parameter
            )
        except (TypeError, ValueError):
            raise ValueError(
                "Mass and gravitational parameter must be numeric."
            ) from None

        if not np.isfinite(self.mass) or self.mass <= 0:
            raise ValueError("Mass must be positive and finite.")

        if (
            not np.isfinite(self.gravitational_parameter)
            or self.gravitational_parameter <= 0
        ):
            raise ValueError(
                "Gravitational parameter must be positive and finite."
            )

        # Validate three-dimensional position and velocity
        self.position = self._validate_vector(position, "position")
        self.velocity = self._validate_vector(velocity, "velocity")

        # Acceleration is calculated by the physics engine
        self.acceleration = np.zeros(3, dtype=float)

    @staticmethod
    def _validate_vector(vector, name):
        """
        Validate and return a three-dimensional numerical vector.
        """

        try:
            vector = np.asarray(vector, dtype=float)
        except (TypeError, ValueError):
            raise ValueError(
                f"{name.capitalize()} must contain numerical values."
            ) from None

        if vector.shape != (3,):
            raise ValueError(
                f"{name.capitalize()} must contain exactly three values."
            )

        if not np.all(np.isfinite(vector)):
            raise ValueError(
                f"{name.capitalize()} values must all be finite."
            )

        return vector.copy()

    def __str__(self):
        """Return a readable description of the particle."""

        return (
            f"Particle: {self.name}\n"
            f"Mass: {self.mass:.3e} kg\n"
            f"Gravitational parameter: "
            f"{self.gravitational_parameter:.8e} m^3/s^2\n"
            f"Position: {self.position} m\n"
            f"Velocity: {self.velocity} m/s"
        )
