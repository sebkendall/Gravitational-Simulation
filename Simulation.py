
"""
Simulation management for gravitational N-body systems.

This module coordinates numerical integration, advances simulation
time, and records the system's total energy throughout a run.
"""

import numpy as np

from physics import calculate_accelerations
from analysis import calculate_total_energy

from integrators import (
    euler_step,
    euler_cromer_step,
    velocity_verlet_step
)


class Simulation:
    """
    Manages the evolution of a gravitational N-body simulation.

    Parameters
    ----------
    particles : iterable
        Particle objects representing the bodies in the simulation.
    dt : float
        Positive timestep in seconds.
    method : str, optional
        Numerical integration method. Options are:
        "euler", "euler_cromer", and "verlet".

    Attributes
    ----------
    particles : list
        Bodies being simulated.
    dt : float
        Timestep in seconds.
    method : str
        Selected integration method.
    time : float
        Elapsed simulation time in seconds.
    energy_history : list
        Total system energy recorded at each timestep.
    time_history : list
        Simulation times corresponding to energy_history.
    """

    AVAILABLE_METHODS = {
        "euler": euler_step,
        "euler_cromer": euler_cromer_step,
        "verlet": velocity_verlet_step
    }

    def __init__(self, particles, dt, method="verlet"):

        # Validate the particle collection
        self.particles = list(particles)

        if not self.particles:
            raise ValueError(
                "The simulation must contain at least one particle."
            )

        # Validate the timestep
        if (
            isinstance(dt, (bool, np.bool_))
            or not isinstance(dt, (int, float, np.integer, np.floating))
            or not np.isfinite(dt)
            or dt <= 0
        ):
            raise ValueError(
                "The timestep must be a positive, finite number."
            )

        # Validate the integration method
        if method not in self.AVAILABLE_METHODS:
            raise ValueError(
                f"Unknown integration method: {method!r}. "
                f"Available methods: {', '.join(self.AVAILABLE_METHODS)}."
            )

        self.dt = float(dt)
        self.method = method

        # Calculate initial gravitational accelerations
        self.accelerations = calculate_accelerations(self.particles)

        # Initialise simulation time and data histories
        self.time = 0.0
        self.energy_history = [
            calculate_total_energy(self.particles)
        ]
        self.time_history = [self.time]

    def step(self):
        """
        Advance the system by one timestep.

        Updates particle positions and velocities using the selected
        integration method, then records the new time and total energy.
        """

        if self.method == "verlet":

            self.accelerations = velocity_verlet_step(
                self.particles,
                self.accelerations,
                self.dt
            )

        else:

            # Calculate accelerations at the current positions
            self.accelerations = calculate_accelerations(
                self.particles
            )

            # Apply the selected integration method
            self.AVAILABLE_METHODS[self.method](
                self.particles,
                self.accelerations,
                self.dt
            )

            # Update accelerations for the next timestep
            self.accelerations = calculate_accelerations(
                self.particles
            )

        # Advance simulation time
        self.time += self.dt

        # Record the system's total energy and elapsed time
        self.energy_history.append(
            calculate_total_energy(self.particles)
        )
        self.time_history.append(self.time)

    def run(self, number_of_steps):
        """
        Run the simulation for a specified number of timesteps.

        Parameters
        ----------
        number_of_steps : int
            Number of timesteps to simulate. Must be a
            non-negative integer.

        Returns
        -------
        Simulation
            The current simulation instance, allowing method chaining.
        """

        if (
            isinstance(number_of_steps, (bool, np.bool_))
            or not isinstance(number_of_steps, (int, np.integer))
            or number_of_steps < 0
        ):
            raise ValueError(
                "The number of steps must be a non-negative integer."
            )

        for _ in range(number_of_steps):
            self.step()

        return self