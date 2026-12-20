import numpy as np

from orbit_sim.integrators import rk4_step

def test_rk4_single_step_exponential_decay():
    # Test the RK4 integrator with a simple exponential decay problem: dy/dt = -y, y(0) = 1
    def derivative(t, y):
        return -y

    t0 = 0
    y0 = np.array([1.0])
    h = 0.1  # Step size

    # Perform a single RK4 step
    y1 = rk4_step(derivative, t0, y0, h)

    # The exact solution after time h is y(h) = exp(-h)
    expected_y1 = np.exp(-h)

    assert np.allclose(y1, expected_y1, atol=1e-7, rtol=0)