import numpy as np
import matplotlib.pyplot as plt

from orbit_sim.integrators import propagate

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
print(coefficients)

plt.figure()
plt.grid()
plt.xlabel('Step size h')
plt.ylabel('Absolute error at t = 1')
plt.title(f'RK4 convergence (slope = {coefficients[0]:.2f})')
plt.loglog(h_list, error_list, marker='o')
plt.savefig("figures/convergence_rk4.png", dpi=150, bbox_inches="tight")
