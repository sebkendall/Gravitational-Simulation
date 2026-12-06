# Gravitational-Simulation
Gravitational N-Body Simulation

Overview

This project investigates the accuracy of a numerical simulation of the Sun and its eight planets using Newtonian gravity.

The research question is:

How accurately can a numerical simulation reproduce the motion of the Sun and its eight planets, and how does its accuracy change over time?

The program models the gravitational interactions between celestial bodies and calculates their positions and velocities over time. It uses several numerical integration methods and compares the simulated results with reference data from NASA's JPL Horizons system.

The project also investigates energy conservation, timestep size and the effect of including additional gravitational bodies.

Installation

Requirements

Python 3

NumPy

Matplotlib

Internet connection for retrieving data from NASA JPL Horizons.

Setup

Open the project folder in Visual Studio Code and open the terminal.

Create a virtual environment:

python3 -m venv .venv

Activate it:

source .venv/bin/activate

Install the required libraries:

python3 -m pip install numpy matplotlib

Project Structure

File

Description

Particle.py

Defines the Particle class used to represent celestial bodies.

physics.py

Calculates gravitational acceleration between bodies.

integrators.py

Implements Euler, Euler-Cromer and Velocity Verlet methods.

analysis.py

Calculates kinetic, potential and total mechanical energy.

Simulation.py

Controls the simulation, advances time and records energy history.

solar_system_setup.py

Retrieves initial planetary data from NASA JPL Horizons and creates the Solar System.

main.py

Compares the three numerical integration methods.

convergence_study.py

Investigates the effect of timestep size on energy conservation.

solar_system_run.py

Runs and plots the full Solar System simulation.

validation.py

Compares simulated planetary positions with JPL reference data.

timestep_validation.py

Compares position accuracy, energy conservation and runtime for different timesteps.

body_comparison.py

Compares a Sun-Earth model with the full nine-body model.

velocity_check.py

Checks the initial velocity data retrieved from JPL Horizons.

Running the Project

Run each experiment from the project directory using the terminal.

Command

Purpose

python3 main.py

Compares Euler, Euler-Cromer and Velocity Verlet.

python3 convergence_study.py

Tests how timestep size affects energy conservation.

python3 solar_system_run.py

Runs and visualises the full Solar System simulation.

python3 validation.py

Compares simulated positions against JPL Horizons.

python3 timestep_validation.py

Tests different timesteps against reference positions.

python3 body_comparison.py

Compares two-body and nine-body simulations.

python3 velocity_check.py

Checks the initial velocity vectors.

Some scripts retrieve data from NASA JPL Horizons, so an internet connection is required.

Numerical Methods and Physics

The simulation calculates the gravitational acceleration acting on each body from every other body in the system.

Three numerical integration methods are implemented:

Euler: A first-order method using the current velocity and acceleration to update motion.

Euler-Cromer: Updates velocity before position, often improving energy behaviour compared with standard Euler.

Velocity Verlet: A second-order method that uses acceleration at both the beginning and end of a timestep. This is the default method for the full Solar System simulation.

The program also calculates the system's kinetic energy, gravitational potential energy and total mechanical energy. Changes in total energy are used to assess numerical energy conservation.

Initial Conditions and Units

Initial positions and velocities are retrieved from NASA's JPL Horizons system.

The current Solar System configuration uses an epoch of 1 January 2026, with state vectors referenced to the Solar System barycentre.

All calculations use SI units:

Quantity

Unit

Mass

kg

Position

m

Velocity

m/s

Acceleration

m/s²

Time

s

Gravitational parameter

m³/s²

Energy

J

The initial conditions and gravitational parameters are defined in solar_system_setup.py.

Adding Additional Bodies

The project uses a reusable Particle class, allowing users to define additional bodies without changing the gravitational calculations or numerical integration methods.

To create a new body:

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

Add the new particle to an existing particle list before creating the simulation:

particles.append(new_body)

simulation = Simulation(
    particles=particles,
    dt=21600,
    method="verlet"
)

simulation.run(1460)

The example assumes particles already contains the other bodies.

The mass and gravitational parameter should be physically consistent. Position and velocity must be supplied as three-dimensional vectors in SI units.

Example Results

The following results were obtained during testing.

Integration method comparison

Method

Maximum energy error

Euler

15.3538%

Euler-Cromer

0.02964%

Velocity Verlet

0.0000156%

Full Solar System simulation

Bodies simulated: 9

Duration: 365 days

Timestep: 6 hours

Number of steps: 1,460

Maximum relative energy error: 0.0000166%

Timestep validation

Timestep

Earth position error

6 hours

1,160,100 km

3 hours

1,164,619 km

1 hour

1,165,957 km

Reducing the timestep improved energy conservation but did not reduce the final Earth position error in this experiment. This suggests that factors beyond timestep size affect agreement with the reference planetary positions.

Assumptions and Limitations

The simulation uses a Newtonian point-mass model. It does not currently include:

Relativistic effects.

Moons, asteroids or other smaller Solar System bodies.

Non-gravitational forces.

Other physical effects beyond the gravitational interactions implemented in the model.

The simulation is therefore an approximation of the real Solar System. Its accuracy depends on the initial conditions, physical assumptions and numerical integration method.

Energy conservation and agreement with reference planetary positions are assessed separately, as good energy conservation does not necessarily guarantee accurate planetary positions.

References

NASA Jet Propulsion Laboratory, Horizons System.

Newton's law of universal gravitation.

Numerical integration methods: Euler, Euler-Cromer and Velocity Verlet.