import numpy as np

from orbit_sim.constants import MU_EARTH, R_EARTH
from orbit_sim.dynamics import two_body_derivative
from orbit_sim.integrators import propagate

def test_circular_orbit_radius_constant():
    r = R_EARTH + 400 # km
    v = np.sqrt(MU_EARTH/r)
    T = 2 * np.pi * np.sqrt(r**3/MU_EARTH)

    t0 = 0
    n_orbits = 10
    h = 10 # s
    n_steps = round(n_orbits*T/h)

    state0 = np.array([r, 0, 0, 0, v, 0])

    _, states = propagate(two_body_derivative, t0, state0, h, n_steps)

    radii = np.linalg.norm(states[:,:3], axis=1)

    np.testing.assert_allclose(radii, r, rtol=0, atol=1e-3) # 1 m, in km


def test_circular_orbit_period():
    r = R_EARTH + 400 # km
    v = np.sqrt(MU_EARTH/r)
    T = 2 * np.pi * np.sqrt(r**3/MU_EARTH)

    t0 = 0
    n_orbits = 1
    n_steps = round(n_orbits*T/10)
    h = n_orbits*T/n_steps

    state0 = np.array([r, 0, 0, 0, v, 0])

    _, states = propagate(two_body_derivative, t0, state0, h, n_steps)

    initial_pos = state0[:3]
    final_pos = states[-1,:3]

    distance = np.linalg.norm(final_pos - initial_pos)

    assert distance < 0.1
