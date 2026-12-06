import numpy as np
from physics import calculate_accelerations


def euler_step(particles, accelerations, dt):
    """
    Advances all particles by one standard Euler timestep.
    """

    for particle, acceleration in zip(particles, accelerations):

        # Update position using current velocity
        particle.position += particle.velocity * dt

        # Update velocity using current acceleration
        particle.velocity += acceleration * dt


def euler_cromer_step(particles, accelerations, dt):
    """
    Advances all particles by one Euler-Cromer timestep.
    """

    for particle, acceleration in zip(particles, accelerations):

        # Update velocity first
        particle.velocity += acceleration * dt

        # Update position using the new velocity
        particle.position += particle.velocity * dt


def velocity_verlet_step(particles, accelerations, dt):
    """
    Advances all particles by one Velocity Verlet timestep.

    Returns the new accelerations for use in the next timestep.
    """

    # Store the accelerations at the beginning of the timestep
    old_accelerations = np.array(accelerations, dtype=float)

    # STEP 1: Update all positions
    for particle, acceleration in zip(particles, old_accelerations):

        particle.position += (
            particle.velocity * dt
            + 0.5 * acceleration * dt**2
        )

    # STEP 2: Calculate accelerations at the new positions
    new_accelerations = calculate_accelerations(particles)

    # STEP 3: Update all velocities using the average acceleration
    for particle, old_acceleration, new_acceleration in zip(
        particles, old_accelerations, new_accelerations
    ):

        particle.velocity += (
            0.5 * (old_acceleration + new_acceleration) * dt
        )

    return new_accelerations