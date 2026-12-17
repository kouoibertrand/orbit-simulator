# Orbit simulator: specification

## Questions
1. How does energy error change depending on time step?
2. Does the simulated orbit match the Kepler analytic solution?
3. What is the distance error between the simulated ISS position and its real one after 24 hours?

## What already exists
- Orekit: A reference package for space flight mechanics, developed in Java by CS Group and used by CNES;
- hapsira: An astrodynamics Python package, replacing poliastro;
- SSAPy: A tool by LLNL for space surveillance.

## What this project does differently
Everything is written from scratch to understand each line, and every result is checked against a reference.
## Out of scope
Perturbations, GUI, performance optimization.
## Success criteria
- RK4 convergence: measured order between 3.9 and 4.1 on y' = -y.
- Gravity check: acceleration at Earth's surface within 0.1% of 9.798 m/s².
- Energy: relative energy drift below 1e-8 over 100 orbits (LEO, step 10 s).
- Kepler: simulated period within 0.01% of 2π√(a³/μ).
- ISS after 24 h: position error to be measured and explained (no target yet).