# ============================================================
# GTRCM_PDE_SOLVE_AND_COMPARE.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# CONFIG
# ============================================================

N_THETA = 400
theta = np.linspace(-np.pi, np.pi, N_THETA)
dtheta = theta[1] - theta[0]

EPS = 0.05

NOISE_VALUES = [0.01, 0.02, 0.04, 0.08]
ALIGN_VALUES = np.linspace(0.0, 1.0, 8)

DT = 0.01
STEPS = 4000

# ============================================================
# BASELINE r(θ) FRA DATA (valgfri fallback)
# ============================================================

try:
    r_theta = np.load("r0.npy")
    theta_data = np.load("theta0.npy")

    # bin til grid
    r_interp = np.interp(theta, theta_data, r_theta)

except:
    # fallback (flat)
    r_interp = 1 + 0.5 * np.cos(theta)

# ============================================================
# HJELPEFUNKSJONER
# ============================================================

def normalize(P):
    P = np.maximum(P, 0)
    return P / np.trapezoid(P, theta)


def compute_M(P):
    return np.trapezoid(r_interp * np.sin(theta) * P, theta)


def compute_ratio(P):
    num = np.trapezoid(np.abs(r_interp * np.sin(theta)) * P, theta)
    den = np.trapezoid(np.abs(r_interp * np.cos(theta)) * P, theta)
    return num / den


# ============================================================
# PDE STEP (KORREKT DRIFT)
# ============================================================

def step(P, K, D):

    M = compute_M(P)

    drift = -K * M * np.sin(theta - EPS * M)

    dP = np.zeros_like(P)

    # flux form: -d/dθ (vP) + D d²P/dθ²
    for i in range(1, N_THETA-1):

        flux_plus  = drift[i+1] * P[i+1]
        flux_minus = drift[i-1] * P[i-1]

        d_flux = (flux_plus - flux_minus) / (2 * dtheta)

        diffusion = (P[i+1] - 2*P[i] + P[i-1]) / (dtheta**2)

        dP[i] = -d_flux + D * diffusion

    # periodic BC
    dP[0] = dP[-2]
    dP[-1] = dP[1]

    return normalize(P + DT * dP)


# ============================================================
# MAIN LOOP
# ============================================================

sim_vals = []
theory_vals = []

print("Running PDE-based theory...\n")

for noise in NOISE_VALUES:

    D = noise**2

    for align in ALIGN_VALUES:

        K = align

        # initial distribution (slight noise)
        P = np.ones_like(theta)
        P += 0.01 * np.random.randn(len(theta))
        P = normalize(P)

        # evolve to stationary
        for _ in range(STEPS):
            P = step(P, K, D)

        g_theory = compute_ratio(P)

        print(f"noise={noise:.3f}, align={align:.3f} → theory={g_theory:.3f}")

        theory_vals.append(g_theory)

        # (valgfritt) legg inn sim-data hvis du har det lagret
        # sim_vals.append(...)

# ============================================================
# VIS EN EKSEMPEL DISTRIBUSJON
# ============================================================

plt.figure()
plt.plot(theta, P)
plt.title("Stationary P(theta) from corrected PDE")
plt.xlabel("theta")
plt.ylabel("P(theta)")
plt.grid()
plt.show()

# ============================================================
# HVIS DU HAR SIM DATA
# ============================================================

if len(sim_vals) == len(theory_vals):

    plt.figure()
    plt.scatter(sim_vals, theory_vals)
    plt.plot([0,1],[0,1],'k--')
    plt.xlabel("Simulation g'/g")
    plt.ylabel("Theory g'/g (PDE)")
    plt.title("PDE vs Simulation")
    plt.grid()
    plt.show()

    mse = np.mean((np.array(sim_vals) - np.array(theory_vals))**2)
    print("\nMSE:", mse)