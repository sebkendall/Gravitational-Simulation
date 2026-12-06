import numpy as np


def gravitational_acceleration(particle, other):
    """
    Calculates gravitational acceleration on one body
    due to another body.

    Uses the gravitational parameter GM directly.

    Position: metres
    GM: m^3/s^2
    Acceleration: m/s^2
    """

    displacement = other.position - particle.position

    distance = np.linalg.norm(displacement)

    if distance == 0:
        raise ValueError(
            "Two particles cannot occupy the same position."
        )

    acceleration = (
        other.gravitational_parameter
        * displacement
        / distance**3
    )

    return acceleration


def calculate_accelerations(particles):
    """
    Calculates the total gravitational acceleration
    acting on every particle.
    """

    accelerations = []

    for i, particle in enumerate(particles):

        total_acceleration = np.zeros(3)

        for j, other in enumerate(particles):

            if i != j:
                total_acceleration += gravitational_acceleration(
                    particle, other
                )

        accelerations.append(total_acceleration)

    return np.array(accelerations)
