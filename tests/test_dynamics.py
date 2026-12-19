import pytest

import numpy as np

from orbit_sim.dynamics import two_body_derivative
from orbit_sim.constants import MU_EARTH, R_EARTH

def test_surface_acceleration_at_rest():
    state = np.array([R_EARTH, 0, 0, 0, 0, 0])  # Position in km and velocity in km/s
    t = 0  # Time is not used in the function
    derivative = two_body_derivative(t, state)

    # Check that the derivative is computed correctly
    expected_derivative = np.array([0, 0, 0, -0.009798, 0, 0])
    np.testing.assert_allclose(derivative, expected_derivative, atol=1e-5)


def test_acceleration_points_to_center():
    # Check that the acceleration points towards the center of the Earth
    state = np.array([7000.0, -1200.0, 3000.0, 1.0, 7.0, 0.5])
    t = 0
    derivative = two_body_derivative(t, state)
    r = state[:3]
    a = derivative[3:]
    np.testing.assert_allclose(np.cross(r, a), np.zeros(3), atol=1e-9)
    assert np.dot(r, a) < 0

def test_position_derivative_equals_velocity():
    # Check that the position derivative is equal to the velocity
    state = np.array([7000.0, -1200.0, 3000.0, 1.0, 7.0, 0.5])
    t = 0
    derivative = two_body_derivative(t, state)
    assert np.allclose(derivative[:3], state[3:])

def test_derivative_independent_of_time():
    # Check that the derivative is independent of time
    state = np.array([7000.0, -1200.0, 3000.0, 1.0, 7.0, 0.5])
    t1 = 0
    t2 = 86400
    derivative1 = two_body_derivative(t1, state)
    derivative2 = two_body_derivative(t2, state)
    assert np.allclose(derivative1, derivative2)