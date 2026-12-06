import copy
import json
import urllib.parse
import urllib.request
from datetime import date, timedelta

import numpy as np

from Simulation import Simulation
from solar_system_setup import (
    EPOCH,
    create_solar_system
)


# Simulation settings
SIMULATION_DAYS = 360
DT = 21600  # 6 hours in seconds


def get_jpl_earth_final_position():

    target_date = (
        date.fromisoformat(EPOCH)
        + timedelta(days=SIMULATION_DAYS)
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

    columns = rows[0].split(",")

    position_km = np.array([
        float(value.strip())
        for value in columns[2:5]
    ])

    return position_km * 1000


# Load the same initial conditions for both simulations
print("Loading initial Solar System conditions...")

initial_particles = create_solar_system()

print("\nDownloading JPL final Earth position...")

jpl_position = get_jpl_earth_final_position()


# ==========================================
# 1. RUN THE TWO-BODY SIMULATION
# ==========================================

print("\nRunning Sun-Earth two-body simulation...")

two_body_particles = copy.deepcopy([
    particle
    for particle in initial_particles
    if particle.name in ["Sun", "Earth"]
])

two_body_simulation = Simulation(
    particles=two_body_particles,
    dt=DT,
    method="verlet"
)

number_of_steps = int(
    SIMULATION_DAYS * 86400 / DT
)

two_body_simulation.run(number_of_steps)

two_body_earth = next(
    particle
    for particle in two_body_particles
    if particle.name == "Earth"
)


# ==========================================
# 2. RUN THE NINE-BODY SIMULATION
# ==========================================

print("\nRunning nine-body Solar System simulation...")

nine_body_particles = copy.deepcopy(initial_particles)

nine_body_simulation = Simulation(
    particles=nine_body_particles,
    dt=DT,
    method="verlet"
)

nine_body_simulation.run(number_of_steps)

nine_body_earth = next(
    particle
    for particle in nine_body_particles
    if particle.name == "Earth"
)


# ==========================================
# 3. COMPARE FINAL POSITIONS
# ==========================================

two_body_error = np.linalg.norm(
    two_body_earth.position - jpl_position
)

nine_body_error = np.linalg.norm(
    nine_body_earth.position - jpl_position
)

model_difference = np.linalg.norm(
    two_body_earth.position - nine_body_earth.position
)


# ==========================================
# 4. DISPLAY RESULTS
# ==========================================

print("\n========================================")
print("TWO-BODY VS NINE-BODY COMPARISON")
print("========================================")

print("Simulation duration:", SIMULATION_DAYS, "days")
print("Timestep:", DT / 3600, "hours")
print("Number of steps:", number_of_steps)

print("\nEARTH FINAL POSITION ERRORS")

print(
    f"Sun-Earth model: {two_body_error / 1000:.3f} km"
)

print(
    f"Nine-body model: {nine_body_error / 1000:.3f} km"
)

print(
    f"Difference between model predictions: "
    f"{model_difference / 1000:.3f} km"
)

print("\n========================================")
print("COMPARISON COMPLETE")
print("========================================")
