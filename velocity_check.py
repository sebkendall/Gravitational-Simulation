import json
import urllib.parse
import urllib.request

import numpy as np

from solar_system_setup import (
    BODY_DATA,
    EPOCH,
    create_solar_system
)


def get_jpl_velocity(body_id):

    parameters = {
        "format": "json",
        "COMMAND": f"'{body_id}'",
        "OBJ_DATA": "'NO'",
        "MAKE_EPHEM": "'YES'",
        "EPHEM_TYPE": "'VECTORS'",
        "CENTER": "'500@0'",
        "START_TIME": f"'{EPOCH}'",
        "STOP_TIME": "'2026-01-02'",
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

    table = result.split("$$SOE")[1].split("$$EOE")[0]

    row = next(
        line.strip()
        for line in table.splitlines()
        if line.strip()
    )

    columns = row.split(",")

    velocity = np.array([
        float(value.strip())
        for value in columns[5:8]
    ]) * 1000

    return velocity


# Load the same initial conditions used by the simulation
particles = create_solar_system()

print("\nINITIAL VELOCITY VALIDATION")
print("Epoch:", EPOCH)

for particle in particles:

    jpl_velocity = get_jpl_velocity(
        BODY_DATA[particle.name]["id"]
    )

    simulated_velocity = particle.velocity

    difference = np.linalg.norm(
        simulated_velocity - jpl_velocity
    )

    print(f"\n{particle.name}")
    print("Simulation velocity:", simulated_velocity)
    print("JPL velocity:       ", jpl_velocity)
    print(f"Velocity difference: {difference:.10f} m/s")
