# Gravitational N-Body Simulation of the Solar System

## 1. Project Overview

This project investigates the accuracy of a numerical simulation of the Sun and its eight planets using Newtonian gravity.

### IF YOU ARE VIEWING THIS FROM VS CODE HERE IS THE LINK TO THE PREVIEW ON GITHUB: 
https://github.com/sebkendall/Gravitational-Simulation/blob/main/README.md

**Research question:**

> How accurately can a numerical simulation reproduce the motion of the Sun and its eight planets, and how does its accuracy change over time?

The program models the gravitational interactions between celestial bodies and calculates how their positions and velocities evolve over time. It uses numerical integration methods to approximate planetary motion and compares simulated results with reference data from NASA's Jet Propulsion Laboratory (JPL) Horizons system.

The project investigates:

- The accuracy of different numerical integration methods.
- How timestep size affects simulation accuracy.
- Conservation of total mechanical energy.
- Agreement between simulated and reference planetary positions.
- The effect of including additional gravitational bodies.

## 2. Features

- Newtonian gravitational N-body simulation.
- Simulation of the Sun and all eight planets.
- Three numerical integration methods: Euler, Euler-Cromer and Velocity Verlet.
- Calculation of gravitational acceleration between bodies.
- Calculation of kinetic, potential and total mechanical energy.
- Energy conservation monitoring.
- Comparison against NASA JPL Horizons reference data.
- Timestep convergence and validation studies.
- Comparison of simplified and full Solar System models.
- Graphical visualisation of simulation results.
- Reusable particle-based structure allowing users to introduce additional bodies.

## 3. Project Structure

The project is divided into separate Python modules so that physics, numerical methods, simulation management and data analysis are handled independently.

| File | Description |
|---|---|
| `Particle.py` | Defines the `Particle` class used to represent individual celestial bodies. |
| `physics.py` | Calculates gravitational acceleration between particles. |
| `integrators.py` | Implements Euler, Euler-Cromer and Velocity Verlet integration methods. |
| `analysis.py` | Calculates kinetic, potential and total mechanical energy. |
| `Simulation.py` | Manages the simulation, advances time and records energy history. |
| `solar_system_setup.py` | Retrieves initial planetary state vectors from NASA JPL Horizons and creates the Solar System. |
| `main.py` | Compares the three numerical integration methods using a Sun-Earth system. |
| `convergence_study.py` | Investigates how timestep size affects energy conservation. |
| `solar_system_run.py` | Runs and visualises the full nine-body Solar System simulation. |
| `validation.py` | Compares simulated planetary positions against JPL reference positions. |
| `timestep_validation.py` | Compares position accuracy, energy conservation and runtime for different timesteps. |
| `body_comparison.py` | Compares a simplified Sun-Earth model with the full nine-body model. |
| `velocity_check.py` | Checks the initial velocity vectors retrieved from JPL Horizons. |

## 4. Installation

### Requirements

- Python 3
- NumPy
- Matplotlib
- Internet connection for retrieving planetary state vectors and reference data from NASA JPL Horizons.

### Step 1: Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

Alternatively, download the repository as a ZIP file from GitHub.

### Step 2: Open the project directory

```bash
cd Gravitational-Simulation
```

### Step 3: Create a virtual environment

```bash
python3 -m venv .venv
```

### Step 4: Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
python3 -m pip install numpy matplotlib
```

Alternatively, if a `requirements.txt` file is provided:

```bash
python3 -m pip install -r requirements.txt
```

## 5. Running the Project

### Running Order

The project is organised into reusable Python modules and independent experiment scripts.

The core modules (`Particle.py`, `physics.py`, `integrators.py`, `analysis.py` and `Simulation.py`) are imported automatically when required. They should not be run individually.

To explore the project, the recommended running order is:

1. `main.py` – compare numerical integration methods.
2. `convergence_study.py` – investigate timestep convergence.
3. `solar_system_run.py` – run the full nine-body Solar System simulation.
4. `validation.py` – compare simulated positions against JPL reference data.
5. `timestep_validation.py` – investigate timestep effects on accuracy and runtime.
6. `body_comparison.py` – compare two-body and nine-body models.
7. `velocity_check.py` – verify the initial velocity data.

Each experiment can also be run independently from the project directory using the commands below.

### 5.1 Numerical Integration Comparison

```bash
python3 main.py
```

Compares Euler, Euler-Cromer and Velocity Verlet using a Sun-Earth system over one year.

The program calculates the maximum absolute relative energy error for each method and produces a graph comparing their energy conservation.

### 5.2 Timestep Convergence Study

```bash
python3 convergence_study.py
```

Investigates how changing the timestep affects the energy conservation of the Sun-Earth simulation.

### 5.3 Full Solar System Simulation

```bash
python3 solar_system_run.py
```

Retrieves the initial state vectors for the Sun and eight planets from NASA JPL Horizons, creates the nine particles and runs the full simulation.

The current configuration uses:

- Simulation duration: 365 days.
- Timestep: 6 hours.
- Integration method: Velocity Verlet.
- Number of bodies: 9.

The program produces visualisations of planetary motion and monitors total system energy.

### 5.4 Validation Against JPL Horizons

```bash
python3 validation.py
```

Compares simulated planetary positions with reference positions from NASA JPL Horizons at regular intervals throughout the simulation.

This provides a measure of how closely the simulation reproduces the reference planetary motion.

### 5.5 Timestep Validation

```bash
python3 timestep_validation.py
```

Compares three timestep sizes:

- 6 hours
- 3 hours
- 1 hour

The experiment evaluates:

- Earth's final position error.
- Maximum relative energy error.
- Simulation runtime.

### 5.6 Body Comparison

```bash
python3 body_comparison.py
```

Compares the predicted motion of Earth in a simplified Sun-Earth model and the full nine-body Solar System model.

This investigates how including the gravitational influence of other planets changes the predicted motion.

### 5.7 Initial Velocity Check

```bash
python3 velocity_check.py
```

Checks the initial velocity vectors retrieved through the JPL data retrieval process.

## 6. Physics and Numerical Methods

### 6.1 Gravitational Model

The simulation uses Newton's law of universal gravitation to calculate the gravitational interaction between celestial bodies.

The acceleration of one body due to another is calculated using the gravitational parameter, \(GM\):

\[
\mathbf{a} = GM\frac{\mathbf{r}}{|\mathbf{r}|^3}
\]

The total acceleration acting on each body is the sum of the gravitational accelerations caused by all other bodies in the simulation.

### 6.2 Numerical Integration Methods

Three integration methods are implemented:

**Euler**

A first-order numerical method that updates position and velocity using the current velocity and acceleration.

**Euler-Cromer**

Updates velocity before position. It can improve energy behaviour compared with standard Euler integration for some physical systems.

**Velocity Verlet**

A second-order integration method that uses acceleration at the beginning and end of a timestep to update velocity.

Velocity Verlet is the default method used for the full Solar System simulation.

### 6.3 Energy Analysis

The simulation calculates:

- Kinetic energy.
- Gravitational potential energy.
- Total mechanical energy.

Changes in total energy relative to the initial energy are used to measure numerical energy conservation throughout a simulation.

## 7. Initial Conditions and Units

Initial positions and velocities are retrieved from NASA JPL Horizons.

The current Solar System configuration uses:

| Parameter | Value |
|---|---|
| Epoch | 1 January 2026 |
| Reference centre | Solar System barycentre |
| Reference plane | Ecliptic |
| Reference system | ICRF |
| Position and velocity output | KM-S, converted to SI units |

All calculations use SI units internally:

| Quantity | Unit |
|---|---|
| Mass | kg |
| Position | m |
| Velocity | m/s |
| Acceleration | m/s² |
| Time | s |
| Gravitational parameter | m³/s² |
| Energy | J |

The initial conditions and gravitational parameters are defined in `solar_system_setup.py`.

## 8. Adding Additional Bodies

The project uses a reusable `Particle` class, allowing users to introduce additional bodies without changing the underlying gravitational calculations or numerical integration methods.

Each particle requires:

- A name.
- A mass in kilograms.
- A gravitational parameter in m³/s².
- An initial three-dimensional position in metres.
- An initial three-dimensional velocity in metres per second.

### Example: Creating a New Body

```python
from Particle import Particle
from Simulation import Simulation

G = 6.67430e-11

new_body = Particle(
    name="New Body",
    mass=1.0e23,
    gravitational_parameter=G * 1.0e23,
    position=[2.0e11, 0.0, 0.0],
    velocity=[0.0, 20000.0, 0.0]
)
```

The new particle can be added to an existing collection of particles before creating the simulation:

```python
particles.append(new_body)

simulation = Simulation(
    particles=particles,
    dt=21600,
    method="verlet"
)

simulation.run(1460)
```

Here, `particles` represents an existing list containing the other bodies.

The mass and gravitational parameter should be physically consistent, with \(GM\) approximately equal to the universal gravitational constant multiplied by the mass.

The simulation automatically includes the new body in the gravitational acceleration calculations.

## 9. Example Results

The following results were obtained during testing of the project.

### 9.1 Numerical Integration Comparison

Maximum absolute relative energy error over one year:

| Integration Method | Maximum Energy Error |
|---|---:|
| Euler | 15.3538% |
| Euler-Cromer | 0.02964% |
| Velocity Verlet | 0.0000156% |

Velocity Verlet produced the smallest energy error in this experiment.

### 9.2 Full Solar System Simulation

| Parameter | Result |
|---|---:|
| Number of bodies | 9 |
| Simulation duration | 365 days |
| Timestep | 6 hours |
| Number of timesteps | 1,460 |
| Maximum relative energy error | 0.0000166% |

### 9.3 Timestep Validation

Results from the 360-day simulation:

| Timestep | Earth Position Error | Maximum Energy Error | Runtime |
|---|---:|---:|---:|
| 6 hours | 1,160,100.057 km | 0.0000166% | 0.40 s |
| 3 hours | 1,164,618.503 km | 0.00000415% | 0.73 s |
| 1 hour | 1,165,957.310 km | 0.000000461% | 2.19 s |

Reducing the timestep improved energy conservation and increased computational runtime.

However, the final Earth position error did not decrease with smaller timesteps in this experiment.

This demonstrates that energy conservation alone does not guarantee agreement with reference planetary positions. Other factors, including physical assumptions and omitted influences in the model, can affect the results.

## 10. Assumptions and Limitations

The simulation uses a Newtonian point-mass model. It does not currently include:

- Relativistic effects.
- Moons, asteroids or other smaller Solar System bodies.
- Non-gravitational forces.
- Physical effects beyond the gravitational interactions implemented in the model.

The simulation is therefore an approximation of the real Solar System.

Its accuracy depends on the initial conditions, gravitational parameters, physical assumptions and numerical integration method.

Energy conservation and agreement with reference planetary positions are assessed separately because good energy conservation does not necessarily guarantee accurate planetary positions.

## 11. References

- [NASA Jet Propulsion Laboratory – Horizons System](https://ssd.jpl.nasa.gov/horizons/)
- Newton's law of universal gravitation.
- Numerical integration methods: Euler, Euler-Cromer and Velocity Verlet.
