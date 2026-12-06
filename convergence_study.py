import numpy as np
import matplotlib.pyplot as plt

from Particle import Particle
from Simulation import Simulation


# ==========================================
# 1. CREATE THE SUN-EARTH SYSTEM
# ==========================================


def create_sun_earth_system():

    G = 6.67430e-11

    sun_mass = 1.989e30
    earth_mass = 5.972e24

    sun = Particle(
        name="Sun",
        mass=sun_mass,
        gravitational_parameter=G * sun_mass,
        position=[0, 0, 0],
        velocity=[0, 0, 0]
    )

    earth = Particle(
        name="Earth",
        mass=earth_mass,
        gravitational_parameter=G * earth_mass,
        position=[1.496e11, 0, 0],
        velocity=[0, 29780, 0]
    )

    return [sun, earth]


# ==========================================
# 2. DEFINE TIMESTEPS
# ==========================================

timesteps = [
    86400,  # 1 day
    43200,  # 12 hours
    21600,  # 6 hours
    10800,  # 3 hours
    3600    # 1 hour
]

simulation_days = 365

results = []


# ==========================================
# 3. RUN THE SIMULATIONS
# ==========================================

for dt in timesteps:

    particles = create_sun_earth_system()

    number_of_steps = int(
        simulation_days * 86400 / dt
    )

    simulation = Simulation(
        particles=particles,
        dt=dt,
        method="verlet"
    )

    simulation.run(number_of_steps)

    # Calculate maximum relative energy error

    energy = np.array(simulation.energy_history)

    initial_energy = energy[0]

    energy_error = (
        (energy - initial_energy) / abs(initial_energy)
    ) * 100

    maximum_error = np.max(np.abs(energy_error))

    results.append(maximum_error)

    print(
        f"Timestep: {dt / 3600:5.1f} hours | "
        f"Maximum energy error: {maximum_error:.8e}%"
    )


# ==========================================
# 4. PLOT THE RESULTS
# ==========================================

timestep_hours = np.array(timesteps) / 3600

plt.figure(figsize=(9, 6))

plt.loglog(
    timestep_hours,
    results,
    marker="o"
)

plt.xlabel("Timestep (hours)")
plt.ylabel("Maximum Relative Energy Error (%)")

plt.title("Timestep Convergence: Velocity Verlet")

plt.grid(True, which="both")
plt.tight_layout()

plt.show()
