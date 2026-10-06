# ============================================================
# GTRCM_FOKKER_PLANCK_SOLVER.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# grid
N_THETA = 400
theta = np.linspace(-np.pi, np.pi, N_THETA)
dtheta = theta[1] - theta[0]

# params
EPS = 0.05
ALIGN = 0.5
K = EPS * ALIGN
D = 0.02**2

# initial P
P = np.ones_like(theta)
P /= np.trapezoid(P, theta)

# mock r(θ) (kan erstattes senere)
r = np.ones_like(theta)


def compute_M(P):
    return np.trapezoid(r * np.sin(theta) * P, theta)


def step(P):

    M = compute_M(P)

    dP = np.zeros_like(P)

    # finite difference
    for i in range(1, len(theta)-1):

        dP[i] = (
            K * M * (P[i+1] - P[i-1]) / (2*dtheta)
            + D * (P[i+1] - 2*P[i] + P[i-1]) / (dtheta**2)
        )

    # periodic BC
    dP[0] = dP[-2]
    dP[-1] = dP[1]

    return P + 0.01 * dP


# evolve
for _ in range(5000):
    P = step(P)
    P = np.maximum(P, 0)
    P /= np.trapezoid(P, theta)


# plot
plt.plot(theta, P)
plt.title("Stationary P(theta) from Fokker-Planck")
plt.show()