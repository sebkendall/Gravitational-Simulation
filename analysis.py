import numpy as np

# Universal gravitational constant (SI units)
G = 6.67430e-11


def calculate_kinetic_energy(particles):
    total_kinetic_energy = 0.0

    for particle in particles:
        speed_squared = np.dot(
            particle.velocity,
            particle.velocity
        )

        total_kinetic_energy += (
            0.5 * particle.mass * speed_squared
        )

    return total_kinetic_energy


def calculate_potential_energy(particles):
    total_potential_energy = 0.0

    for i in range(len(particles)):
        for j in range(i + 1, len(particles)):

            displacement = (
                particles[j].position - particles[i].position
            )

            distance = np.linalg.norm(displacement)

            if distance == 0:
                raise ValueError(
                    "Two particles cannot occupy the same position."
                )

            total_potential_energy -= (
                G
                * particles[i].mass
                * particles[j].mass
                / distance
            )

    return total_potential_energy


def calculate_total_energy(particles):
    kinetic = calculate_kinetic_energy(particles)
    potential = calculate_potential_energy(particles)

    return kinetic + potential
