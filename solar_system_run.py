import numpy as np
import matplotlib.pyplot as plt

from Simulation import Simulation
from solar_system_setup import create_solar_system


# ==========================================
# 1. LOAD THE SOLAR SYSTEM
# ==========================================

particles = create_solar_system()

print("\nSolar System loaded successfully.")
print("Number of bodies:", len(particles))


# ==========================================
# 2. SET SIMULATION PARAMETERS
# ==========================================

dt = 21600  # Six hours in seconds

simulation_days = 365

number_of_steps = int(
    simulation_days * 86400 / dt
)

simulation = Simulation(
    particles=particles,
    dt=dt,
    method="verlet"
)


# ==========================================
# 3. RECORD INITIAL POSITIONS
# ==========================================

position_history = {
    particle.name: [particle.position.copy()]
    for particle in particles
}


# ==========================================
# 4. RUN THE SIMULATION
# ==========================================

print("\nRunning the Solar System simulation...")

for step in range(number_of_steps):

    simulation.step()

    for particle in particles:

        position_history[particle.name].append(
            particle.position.copy()
        )

print("\nSIMULATION COMPLETE")

print("Simulation duration:", simulation.time / 86400, "days")
print("Number of timesteps:", number_of_steps)


# ==========================================
# 5. CONVERT POSITIONS INTO ASTRONOMICAL UNITS
# ==========================================

AU = 1.495978707e11

for name in position_history:

    position_history[name] = (
        np.array(position_history[name]) / AU
    )


# ==========================================
# 6. PLOT ALL NINE BODIES
# ==========================================

plt.figure(figsize=(10, 10))

for name, positions in position_history.items():

    plt.plot(
        positions[:, 0],
        positions[:, 1],
        label=name
    )

    plt.scatter(
        positions[0, 0],
        positions[0, 1],
        s=15
    )

plt.xlabel("X Position (AU)")
plt.ylabel("Y Position (AU)")

plt.title("Solar System Orbits: One Year")

plt.axis("equal")
plt.legend()
plt.grid()
plt.tight_layout()

plt.show()


# ==========================================
# 7. PLOT THE INNER PLANETS
# ==========================================

plt.figure(figsize=(9, 9))

inner_planets = [
    "Mercury",
    "Venus",
    "Earth",
    "Mars"
]

for name in inner_planets:

    positions = position_history[name]

    plt.plot(
        positions[:, 0],
        positions[:, 1],
        label=name
    )

    plt.scatter(
        positions[0, 0],
        positions[0, 1],
        s=20
    )

plt.xlabel("X Position (AU)")
plt.ylabel("Y Position (AU)")

plt.title("Inner Solar System Orbits: One Year")

plt.axis("equal")
plt.legend()
plt.grid()
plt.tight_layout()

plt.show()


# ==========================================
# 8. CALCULATE ENERGY CONSERVATION
# ==========================================

energy = np.array(simulation.energy_history)

initial_energy = energy[0]

energy_error = (
    (energy - initial_energy) / abs(initial_energy)
) * 100

maximum_energy_error = np.max(
    np.abs(energy_error)
)

print("\nENERGY CONSERVATION")

print(
    "Maximum relative energy error:",
    np.max(
        np.abs(
            (np.array(simulation.energy_history)
             - simulation.energy_history[0])
            / abs(simulation.energy_history[0])
        )
    ) * 100,
    "%"
)