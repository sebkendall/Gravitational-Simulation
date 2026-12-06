import copy
import json
import urllib.parse
import urllib.request
from datetime import date, timedelta
import time

import numpy as np

from Simulation import Simulation
from solar_system_setup import (
    BODY_DATA,
    EPOCH,
    create_solar_system
)


# ==========================================
# 1. SIMULATION SETTINGS
# ==========================================

simulation_days = 360

timesteps = [
    21600,  # 6 hours
    10800,  # 3 hours
    3600    # 1 hour
]

AU = 1.495978707e11


# ==========================================
# 2. DOWNLOAD JPL EARTH POSITION AT DAY 360
# ==========================================

def get_jpl_earth_final_position():

    target_date = (
        date.fromisoformat(EPOCH)
        + timedelta(days=simulation_days)
    )

    stop_date = target_date + timedelta(days=1)

    parameters = {
        "format": "json",
        "COMMAND": "'399'",
        "OBJ_DATA": "'NO'",
        "MAKE_EPHEM": "'YES'",
        "EPHEM_TYPE": "'VECTORS'",
        "CENTER": "'500@0'",
        "START_TIME": f"'{target_date.isoformat()}'",
        "STOP_TIME": f"'{stop_date.isoformat()}'",
        "STEP_SIZE": "'1 d'",
        "REF_SYSTEM": "'ICRF'",
        "REF_PLANE": "'ECLIPTIC'",
        "OUT_UNITS": "'KM-S'",
        "VEC_TABLE": "'2'",
        "VEC_CORR": "'NONE'",
        "CSV_FORMAT": "'YES'",
        "VEC_LABELS": "'NO'"
    }

    url = (
        "https://ssd.jpl.nasa.gov/api/horizons.api?"
        + urllib.parse.urlencode(parameters)
    )

    with urllib.request.urlopen(url, timeout=60) as response:
        data = json.loads(response.read().decode("utf-8"))

    if data.get("error"):
        raise RuntimeError(data["error"])

    result = data["result"]

    if "$$SOE" not in result or "$$EOE" not in result:
        raise RuntimeError("JPL returned no Earth position data.")

    table = result.split("$$SOE")[1].split("$$EOE")[0]

    rows = [
        line.strip()
        for line in table.splitlines()
        if line.strip()
    ]

    if not rows:
        raise RuntimeError("No Earth position was returned.")

    columns = rows[0].split(",")

    position_km = np.array([
        float(value.strip())
        for value in columns[2:5]
    ])

    return position_km * 1000


# ==========================================
# 3. LOAD INITIAL CONDITIONS
# ==========================================

print("Loading initial Solar System conditions...")

initial_particles = create_solar_system()

print("\nDownloading JPL final Earth position...")

jpl_earth_final = get_jpl_earth_final_position()

print("Reference position downloaded.")


# ==========================================
# 4. RUN EACH TIMESTEP
# ==========================================

results = []

for dt in timesteps:

    print("\n--------------------------------")
    print("Testing timestep:", dt / 3600, "hours")
    print("--------------------------------")

    # Start every simulation from identical conditions
    particles = copy.deepcopy(initial_particles)

    number_of_steps = int(
        simulation_days * 86400 / dt
    )

    simulation = Simulation(
        particles=particles,
        dt=dt,
        method="verlet"
    )

    start_time = time.perf_counter()

    simulation.run(number_of_steps)

    elapsed_time = time.perf_counter() - start_time

    # Find the simulated Earth
    earth = next(
        particle for particle in particles
        if particle.name == "Earth"
    )

    # Calculate final position error
    position_difference = np.linalg.norm(
        earth.position - jpl_earth_final
    )

    position_error_km = position_difference / 1000

    # Calculate maximum energy error
    energy = np.array(simulation.energy_history)

    initial_energy = energy[0]

    energy_error = (
        (energy - initial_energy) / abs(initial_energy)
    ) * 100

    maximum_energy_error = np.max(
        np.abs(energy_error)
    )

    results.append({
        "timestep": dt / 3600,
        "position_error": position_error_km,
        "energy_error": maximum_energy_error,
        "runtime": elapsed_time
    })

    print("Number of steps:", number_of_steps)

    print(
        f"Earth position error: "
        f"{position_error_km:.3f} km"
    )

    print(
        f"Maximum energy error: "
        f"{maximum_energy_error:.8e}%"
    )

    print(
        f"Simulation runtime: "
        f"{elapsed_time:.2f} seconds"
    )


# ==========================================
# 5. DISPLAY COMPARISON
# ==========================================

print("\n================================")
print("TIMESTEP VALIDATION RESULTS")
print("================================")

for result in results:

    print(
        f"Timestep: {result['timestep']:5.1f} hours | "
        f"Position error: {result['position_error']:.3f} km | "
        f"Energy error: {result['energy_error']:.8e}% | "
        f"Runtime: {result['runtime']:.2f} s"
    )