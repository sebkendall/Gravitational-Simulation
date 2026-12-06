
import numpy as np
import matplotlib.pyplot as plt

from Particle import Particle
from Simulation import Simulation


# ==========================================
# 1. DEFINE THE INITIAL CONDITIONS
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
# 2. SET SIMULATION PARAMETERS
# ==========================================

dt = 86400
number_of_steps = 365

methods = [
    "euler",
    "euler_cromer",
    "verlet"
]

results = {}


# ==========================================
# 3. RUN EACH INTEGRATION METHOD
# ==========================================

for method in methods:

    print("\nRunning:", method)

    particles = create_sun_earth_system()

    simulation = Simulation(
        particles=particles,
        dt=dt,
        method=method
    )

    simulation.run(number_of_steps)

    # Calculate signed percentage energy error
    energy = np.array(simulation.energy_history)

    initial_energy = energy[0]

    percentage_energy_error = (
        (energy - initial_energy) / abs(initial_energy)
    ) * 100

    time_days = (
        np.array(simulation.time_history) / 86400
    )

    # Store the results
    results[method] = {
        "time": time_days,
        "energy_error": percentage_energy_error
    }

    # Calculate maximum absolute energy error
    maximum_error = np.max(
        np.abs(percentage_energy_error)
    )

    print(
        "Maximum absolute energy error:",
        maximum_error,
        "%"
    )

# ==========================================
# 4. PLOT THE COMPARISON
# ==========================================

plt.figure(figsize=(10, 6))

for method in methods:

    plt.plot(
        results[method]["time"],
        results[method]["energy_error"],
        label=method.replace("_", " ").title()
    )

plt.xlabel("Time (days)")
plt.ylabel("Relative Energy Error (%)")

plt.title("Energy Conservation: Comparison of Integration Methods")

plt.axhline(0, color="black", linewidth=0.8)

plt.legend()
plt.grid()
plt.tight_layout()

plt.show()

# ==========================================
# 5. ZOOM IN ON EULER-CROMER AND VERLET
# ==========================================

plt.figure(figsize=(10, 6))

for method in ["euler_cromer", "verlet"]:

    plt.plot(
        results[method]["time"],
        results[method]["energy_error"],
        label=method.replace("_", " ").title()
    )

plt.xlabel("Time (days)")
plt.ylabel("Relative Energy Error (%)")

plt.title("Energy Conservation: Euler-Cromer vs Verlet")

plt.axhline(0, color="black", linewidth=0.8)

plt.legend()
plt.grid()
plt.tight_layout()

plt.show()


# ==========================================
# 6. PRINT EXACT ERROR VALUES
# ==========================================

print("\nMAXIMUM ABSOLUTE ENERGY ERRORS")

for method in methods:

    maximum_error = np.max(
        np.abs(results[method]["energy_error"])
    )

    print(f"{method}: {maximum_error:.8e}%")
