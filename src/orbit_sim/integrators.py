def rk4_step(f, t, state, h):
    """
    Performs a single step of the 4th-order Runge-Kutta integration method.

    Parameters:
    - f: The derivative function that takes time and state as inputs
    - t: Current time
    - state: Current state vector
    - h: Step size

    Returns:
    - The state vector after taking a step of size h
    """
    k1 = f(t, state)
    k2 = f(t + h / 2, state + h * k1 / 2)
    k3 = f(t + h / 2, state + h * k2 / 2)
    k4 = f(t + h, state + h * k3)

    return state + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)