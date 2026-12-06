
import json
import urllib.parse
import urllib.request
import numpy as np
from datetime import date, timedelta
from Particle import Particle


# ==========================================
# 1. SOLAR SYSTEM DATA
# ==========================================

# Masses in kilograms
BODY_DATA = {
    "Sun":      {"id": "10",  "gm": 1.3271244004127942e20},
    "Mercury":  {"id": "199", "gm": 2.2031868551e13},
    "Venus":    {"id": "299", "gm": 3.2485859200e14},
    "Earth":    {"id": "399", "gm": 3.98600435507e14},
    "Mars":     {"id": "499", "gm": 4.2828375816e13},
    "Jupiter":  {"id": "599", "gm": 1.267127641e17},
    "Saturn":   {"id": "699", "gm": 3.79405848418e16},
    "Uranus":   {"id": "799", "gm": 5.7945564e15},
    "Neptune":  {"id": "899", "gm": 6.83652710058e15}
}

EPOCH = "2026-01-01"
STOP_TIME = (date.fromisoformat(EPOCH) + timedelta(days=1)).isoformat()


# ==========================================
# 2. DOWNLOAD A BODY'S JPL STATE VECTOR
# ==========================================

def get_jpl_state_vector(body_id):

    parameters = {
        "format": "json",
        "COMMAND": f"'{body_id}'",
        "OBJ_DATA": "'NO'",
        "MAKE_EPHEM": "'YES'",
        "EPHEM_TYPE": "'VECTORS'",
        "CENTER": "'500@0'",
        "START_TIME": f"'{EPOCH}'",
        "STOP_TIME": f"'{STOP_TIME}'",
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

    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    if data.get("error"):
        raise RuntimeError(data["error"])

    result = data["result"]

    # Extract the data between the JPL markers
    if "$$SOE" not in result or "$$EOE" not in result:
        raise RuntimeError(
            f"JPL returned no usable vector table for body {body_id}."
        )

    table = result.split("$$SOE")[1].split("$$EOE")[0]

    rows = [
        line.strip()
        for line in table.splitlines()
        if line.strip()
    ]

    if not rows:
        raise RuntimeError(
            f"No vector data found for body {body_id}."
        )

    # Read the CSV data row
    columns = rows[0].split(",")

    if len(columns) < 8:
        raise RuntimeError(
            f"Unexpected JPL data format for body {body_id}: "
            f"{rows[0]}"
        )

    # Extract X, Y, Z, VX, VY and VZ
    values = [
        float(value.strip())
        for value in columns[2:8]
    ]

    # Convert position from kilometres to metres
    position = np.array(values[:3]) * 1000

    # Convert velocity from km/s to m/s
    velocity = np.array(values[3:6]) * 1000

    return position, velocity

# ==========================================
# 3. CREATE THE SOLAR SYSTEM
# ==========================================

def create_solar_system():

    particles = []

    for name, data in BODY_DATA.items():

        print(f"Downloading {name}...")

        position, velocity = get_jpl_state_vector(
            data["id"]
        )

        particle = Particle(
            name=name,
            mass=data["gm"] / 6.67430e-11,
            gravitational_parameter=data["gm"],
            position=position,
            velocity=velocity
        )

        particles.append(particle)

    return particles


# ==========================================
# 4. DISPLAY THE INITIAL CONDITIONS
# ==========================================

if __name__ == "__main__":

    solar_system = create_solar_system()

    print("\nSOLAR SYSTEM INITIAL CONDITIONS")
    print("Epoch:", EPOCH)
    print("Number of bodies:", len(solar_system))

    for particle in solar_system:

        print("\n", particle)