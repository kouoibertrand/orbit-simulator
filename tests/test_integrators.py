import numpy as np

from orbit_sim.integrators import propagate, rk4_step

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


def test_propagate_exponential_decay_at_t1():
    # Test the RK4 integrator over 10 steps, with a simple exponential decay problem: dy/dt = -y, y(0) = 1
    def derivative(t, y):
        return -y
    
    t0 = 0
    y0 = np.array([1.0])
    h = 0.1  # Step size
    n_steps = 10

    # Perform over 10 steps
    t, y = propagate(derivative, t0, y0, h, n_steps)

    # The exact solution after 10 steps is y = exp(-1)
    expected_y_t1 = np.exp(-h*n_steps)

    assert np.allclose(y[-1], expected_y_t1, atol=0, rtol=1e-6)


def test_rk4_convergence_order():
    def derivative(t, y):
        return -y

    error_list = []
    h_list = [0.2, 0.1, 0.05, 0.025, 0.0125]

    t0 = 0
    tf = 1

    y0 = np.array([1.0])

    for h in h_list:
        n_steps = round((tf-t0)/h)
        _, y = propagate(derivative, t0, y0, h, n_steps)
        error = np.abs(y[-1, 0]-np.exp(-tf))
        error_list.append(error)

    coefficients = np.polyfit(np.log(h_list), np.log(error_list), 1)
    slope = coefficients[0]

    assert 3.9 < slope < 4.1