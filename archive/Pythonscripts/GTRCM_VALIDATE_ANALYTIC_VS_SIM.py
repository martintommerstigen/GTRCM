# ============================================================
# GTRCM_VALIDATE_ANALYTIC_VS_SIM.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i0, i1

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

# ============================================================
# FUNCTIONS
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


def fit_bimodal(theta):

    R = np.mean(np.cos(theta))
    kappa = max(1e-3, 2 * abs(R))
    w = np.mean(np.abs(theta) > np.pi / 2)

    return kappa, np.clip(w, 0.0, 0.5)


def analytic_ratio(kappa, w):

    I0 = i0(kappa)
    I1 = i1(kappa)

    num = (1 - w)*(np.exp(kappa) - 1.0) + w*(1.0 - np.exp(-kappa))

    denom_factor = (1.0 - 2.0*w)

    if abs(denom_factor) < 1e-6 or I1 == 0:
        return np.nan

    den = kappa * denom_factor * I1

    return (2.0 / np.pi) * (num / den)

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    sim_vals = []
    ana_vals = []

    print("Running validation...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta = collect_theta(states)

            g_sim = compute_ratio(states)
            kappa, w = fit_bimodal(theta)
            g_ana = analytic_ratio(kappa, w)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, ana={g_ana:.3f}")

            if not np.isnan(g_ana):
                sim_vals.append(g_sim)
                ana_vals.append(g_ana)

    sim_vals = np.array(sim_vals)
    ana_vals = np.array(ana_vals)

    plt.figure()
    plt.scatter(sim_vals, ana_vals)
    plt.plot([0, 1], [0, 1])
    plt.xlabel("Simulation g'/g")
    plt.ylabel("Analytic g'/g")
    plt.title("Analytic vs Simulation")
    plt.grid()
    plt.show()

    mse = np.mean((sim_vals - ana_vals)**2)
    r2 = 1 - np.sum((sim_vals - ana_vals)**2) / np.sum((sim_vals - np.mean(sim_vals))**2)

    print("\n---- VALIDATION ----")
    print(f"MSE = {mse:.6f}")
    print(f"R²  = {r2:.6f}")