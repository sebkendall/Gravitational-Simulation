
import json
import urllib.parse
import urllib.request
from datetime import date, timedelta
import numpy as np
import matplotlib.pyplot as plt
from Simulation import Simulation
from solar_system_setup import BODY_DATA, EPOCH, create_solar_system


# ==========================================
# 1. SIMULATION SETTINGS
# ==========================================

dt = 21600  # Six hours

checkpoint_days = np.arange(0, 361, 30)

simulation_days = 360

number_of_steps = int(
    simulation_days * 86400 / dt
)


# ==========================================
# 2. DOWNLOAD JPL REFERENCE POSITIONS
# ==========================================

def get_jpl_position_history(body_id):

    start_date = date.fromisoformat(EPOCH)
    stop_date = start_date + timedelta(days=simulation_days)

    parameters = {
        "format": "json",
        "COMMAND": f"'{body_id}'",
        "OBJ_DATA": "'NO'",
        "MAKE_EPHEM": "'YES'",
        "EPHEM_TYPE": "'VECTORS'",
        "CENTER": "'500@0'",
        "START_TIME": f"'{start_date.isoformat()}'",
        "STOP_TIME": f"'{stop_date.isoformat()}'",
        "STEP_SIZE": "'30 d'",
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
        raise RuntimeError(
            f"No JPL vector data found for body {body_id}."
        )

    table = result.split("$$SOE")[1].split("$$EOE")[0]

    positions = []
    epochs_jd = []

    for line in table.splitlines():

        line = line.strip()

        if not line:
            continue

        columns = line.split(",")

        if len(columns) < 5:
            continue

        # Extract the Julian Date (TDB)
        epoch_jd = float(columns[0].strip())
        epochs_jd.append(epoch_jd)

        # Extract X, Y and Z positions in kilometres
        position_km = [
            float(value.strip())
            for value in columns[2:5]
        ]

        # Convert kilometres to metres
        positions.append(
            np.array(position_km) * 1000
        )

    if len(positions) != len(checkpoint_days):
        raise RuntimeError(
            f"Expected {len(checkpoint_days)} JPL positions "
            f"for body {body_id}, but received {len(positions)}."
        )

    return np.array(positions), np.array(epochs_jd)


# ==========================================
# 3. CREATE AND RUN OUR SIMULATION
# ==========================================

particles = create_solar_system()

simulation = Simulation(
    particles=particles,
    dt=dt,
    method="verlet"
)

simulated_positions = {
    particle.name: [particle.position.copy()]
    for particle in particles
}

print("\nRunning our Solar System simulation...")

steps_per_checkpoint = int(30 * 86400 / dt)

for step in range(1, number_of_steps + 1):

    simulation.step()

    if step % steps_per_checkpoint == 0:

        for particle in particles:

            simulated_positions[particle.name].append(
                particle.position.copy()
            )

print("Simulation complete.")


# ==========================================
# 4. DOWNLOAD JPL POSITIONS
# ==========================================

jpl_positions = {}
jpl_epochs = None

print("\nDownloading JPL reference positions...")

for name, data in BODY_DATA.items():

    print("Downloading", name)

    positions, epochs = get_jpl_position_history(
        data["id"]
    )

    jpl_positions[name] = positions

    # Check that all bodies use identical reference dates
    if jpl_epochs is None:
        jpl_epochs = epochs

    elif not np.allclose(jpl_epochs, epochs, atol=1e-8):
        raise RuntimeError(
            f"JPL reference dates do not match for {name}."
        )

print("JPL reference positions downloaded.")


# ==========================================
# 5. CHECK JPL REFERENCE DATES
# ==========================================

print("\nJPL REFERENCE DATE CHECK")

for i, day in enumerate(checkpoint_days):

    actual_day = jpl_epochs[i] - jpl_epochs[0]

    print(
        f"Checkpoint {day:3d} days | "
        f"JPL elapsed time: {actual_day:.6f} days"
    )


# ==========================================
# 6. CALCULATE HELIOCENTRIC POSITION ERRORS
# ==========================================

position_errors_km = {}
relative_errors_percent = {}

for name in BODY_DATA:

    if name == "Sun":
        continue

    simulated = np.array(
        simulated_positions[name]
    )

    reference = jpl_positions[name]

    # Calculate planet positions relative to the Sun
    simulated_relative = (
        simulated - np.array(simulated_positions["Sun"])
    )

    reference_relative = (
        reference - jpl_positions["Sun"]
    )

    # Calculate the difference between relative positions
    differences = np.linalg.norm(
        simulated_relative - reference_relative,
        axis=1
    )

    # Convert metres to kilometres
    position_errors_km[name] = differences / 1000

    # Calculate relative error as a percentage
    orbital_distances = np.linalg.norm(
        reference_relative,
        axis=1
    )

    relative_errors_percent[name] = (
        differences / orbital_distances
    ) * 100


# ==========================================
# 7. CHECK EARTH POSITION ERRORS
# ==========================================

earth_simulated = (
    np.array(simulated_positions["Earth"])
    - np.array(simulated_positions["Sun"])
)

earth_reference = (
    jpl_positions["Earth"]
    - jpl_positions["Sun"]
)

print("\nEARTH HELIOCENTRIC POSITION VALIDATION CHECK")

for i, day in enumerate(checkpoint_days):

    difference = np.linalg.norm(
        earth_simulated[i] - earth_reference[i]
    )

    print(
        f"Day {day:3d}: "
        f"Position difference = {difference / 1000:.3f} km"
    )


# ==========================================
# 8. CHECK INITIAL POSITIONS
# ==========================================

print("\nINITIAL POSITION DIFFERENCE CHECK")

for name in BODY_DATA:

    difference = np.linalg.norm(
        simulated_positions[name][0] - jpl_positions[name][0]
    )

    print(f"{name}: {difference:.6f} metres")


# ==========================================
# 9. PRINT POSITION ERROR RESULTS
# ==========================================

print("\nHELIOCENTRIC POSITION ERROR RESULTS")

for name in position_errors_km:

    maximum_error = np.max(position_errors_km[name])

    print(
        f"{name:10s} Maximum position error: "
        f"{maximum_error:.3f} km"
    )


print("\nMAXIMUM RELATIVE POSITION ERRORS")

for name, errors in relative_errors_percent.items():

    print(
        f"{name:10s}: {np.max(errors):.8e}%"
    )



# ==========================================
# 10. PLOT POSITION ERROR AGAINST TIME
# ==========================================

plt.figure(figsize=(11, 7))

for name in BODY_DATA:

    if name == "Sun":
        continue

    plt.plot(
        checkpoint_days,
        position_errors_km[name],
        marker="o",
        label=name
    )

plt.xlabel("Time (days)")
plt.ylabel("Position Error (km)")
plt.title("Solar System Simulation: Position Error Compared with JPL")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()