import numpy as np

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


def propagate(f, t0, state0, h, n_steps):
    """
    Performs n_steps steps of the 4th-order Runge-Kutta integration method.

    Parameters:
    - f: The derivative function that takes time and state as inputs
    - t0: Initial time
    - state0: Initial state
    - h: Step size
    - n_steps: Number of steps

    Returns:
    - The time for each step (NumPy array)
    - The state for each step (NumPy array)
    """
    times = np.array([t0 + step_k*h for step_k in range(n_steps+1)])
    states = np.zeros((n_steps + 1, len(state0)))
    states[0] = state0
    
    for i in range(n_steps):
        current_time = times[i]
        current_state = states[i]
        next_state = rk4_step(f, current_time, current_state, h)
        states[i+1] = next_state

    return times, states