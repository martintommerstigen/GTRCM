# ============================================================
# GTRCM_VALIDATE_BIMODAL_CLOSED_FORM.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i1

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 150
THERM = 100

NOISE_VALUES = [0.01, 0.02, 0.04, 0.08]
ALIGN_VALUES = np.linspace(0.0, 1.0, 8)

EPS = 0.05
EPS_REG = 1e-3  # critical stabilizer

# ============================================================
# CORE MODEL
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)


def evolve(states, noise, align_strength):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

        total = np.zeros(DIM, dtype=complex)

        alignment_accum = 0.0
        weight_accum = 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            r = np.abs(overlap)

            alignment_accum += r * np.sin(theta)
            weight_accum += r

        alignment_field = alignment_accum / weight_accum if weight_accum > 0 else 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)

            theta_eff = theta - EPS * align_strength * alignment_field
            phase = np.exp(1j * theta_eff)

            total += phase * states[j]

        total += noise * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states


# ============================================================
# MEASUREMENTS
# ============================================================

def collect_theta(states):

    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            thetas.append(np.angle(overlap))

    return np.array(thetas)


def compute_ratio(states):

    num = 0.0
    den = 0.0
    count = 0

    for i in range(N):
        for j in range(i+1, N):

            overlap = np.vdot(states[i], states[j])
            r = np.abs(overlap)
            theta = np.angle(overlap)

            num += np.abs(r * np.sin(theta))
            den += np.abs(r * np.cos(theta))
            count += 1

    return (num / count) / (den / count)


# ============================================================
# PARAMETER EXTRACTION
# ============================================================

def estimate_params(theta):

    R = np.mean(np.cos(theta))

    # kappa
    if R < 0.53:
        kappa = 2*R + R**3 + (5/6)*R**5
    elif R < 0.85:
        kappa = -0.4 + 1.39*R + 0.43/(1-R)
    else:
        kappa = 1/(R**3 - 4*R**2 + 3*R)

    kappa = max(kappa, 1e-6)

    # bimodal weight
    w = np.mean(np.abs(theta) > np.pi/2)
    w = np.clip(w, 0.0, 0.499)

    return kappa, w


# ============================================================
# BIMODAL CLOSED FORM
# ============================================================

def bimodal_ratio(kappa, w):

    base = np.sinh(kappa) / (kappa * i1(kappa))
    correction = 1.0 / (1.0 - 2.0*w + EPS_REG)

    return base * correction


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    sim_vals = []
    theory_vals = []

    print("Running bimodal closed-form validation...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta = collect_theta(states)

            g_sim = compute_ratio(states)
            kappa, w = estimate_params(theta)
            g_theory = bimodal_ratio(kappa, w)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, theory={g_theory:.3f}, "
                  f"kappa={kappa:.2f}, w={w:.2f}")

            if np.isfinite(g_theory):
                sim_vals.append(g_sim)
                theory_vals.append(g_theory)

    sim_vals = np.array(sim_vals)
    theory_vals = np.array(theory_vals)

    # ============================================================
    # PLOT
    # ============================================================

    plt.figure()
    plt.scatter(sim_vals, theory_vals)
    plt.plot([0, 1], [0, 1], 'k--')

    plt.xlabel("Simulation g'/g")
    plt.ylabel("Bimodal theory g'/g")
    plt.title("Bimodal Closed-form vs Simulation")
    plt.grid()

    plt.show()

    # ============================================================
    # METRICS
    # ============================================================

    mse = np.mean((sim_vals - theory_vals)**2)
    r2 = 1 - np.sum((sim_vals - theory_vals)**2) / np.sum((sim_vals - np.mean(sim_vals))**2)

    print("\n---- RESULTS ----")
    print(f"MSE = {mse:.6f}")
    print(f"R²  = {r2:.6f}")