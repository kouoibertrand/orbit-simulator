import numpy as np

from orbit_sim.constants import MU_EARTH, R_EARTH

def two_body_derivative(t, state, mu=MU_EARTH):
    """
    Computes the derivative of the state vector for a two-body problem.

    Parameters:
    - t: Time (not used in this function, but included for compatibility with ODE solvers)
    - state: A 6-element array containing the position (x, y, z) and velocity (vx, vy, vz) of the satellite
    - mu: Standard gravitational parameter (default is MU_EARTH)

    Returns:
    - A 6-element array containing the derivatives of the position and velocity
    """
    r = state[:3]  # Position vector
    v = state[3:]  # Velocity vector

    r_norm = np.linalg.norm(r)  # Magnitude of the position vector

    # Compute acceleration due to gravity
    a = -mu * r / r_norm**3

    return np.concatenate((v, a))  # Return concatenated velocity and acceleration