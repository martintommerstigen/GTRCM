# ============================================================
# GTRCM_VALIDATE_MOMENT_EXPANSION.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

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
GRID_POINTS = 1000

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
# KDE
# ============================================================

def ratio_from_kde(theta):

    kde = gaussian_kde(theta)

    grid = np.linspace(-np.pi, np.pi, GRID_POINTS)
    P = kde(grid)
    P /= np.trapezoid(P, grid)

    num = np.trapezoid(np.abs(np.sin(grid)) * P, grid)
    den = np.trapezoid(np.abs(np.cos(grid)) * P, grid)

    return num / den


# ============================================================
# MOMENT APPROXIMATION
# ============================================================

def ratio_from_moment(theta):

    C1 = np.mean(np.cos(2 * theta))

    # First-order approximation
    num = 1 - (2/3) * C1
    den = 1 + (2/3) * C1

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    sim_vals = []
    kde_vals = []
    mom_vals = []

    print("Running moment expansion validation...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta = collect_theta(states)

            g_sim = compute_ratio(states)
            g_kde = ratio_from_kde(theta)
            g_mom = ratio_from_moment(theta)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, kde={g_kde:.3f}, mom={g_mom:.3f}")

            sim_vals.append(g_sim)
            kde_vals.append(g_kde)
            mom_vals.append(g_mom)

    sim_vals = np.array(sim_vals)
    kde_vals = np.array(kde_vals)
    mom_vals = np.array(mom_vals)

    # ============================================================
    # PLOTS
    # ============================================================

    plt.figure()

    plt.scatter(sim_vals, kde_vals, label="KDE", alpha=0.7)
    plt.scatter(sim_vals, mom_vals, label="Moment approx", alpha=0.7)

    plt.plot([0, 1], [0, 1], 'k--')

    plt.xlabel("Simulation g'/g")
    plt.ylabel("Predicted g'/g")
    plt.title("Moment vs Full Distribution")
    plt.legend()
    plt.grid()

    plt.show()

    # ============================================================
    # METRICS
    # ============================================================

    def r2(y_true, y_pred):
        return 1 - np.sum((y_true - y_pred)**2) / np.sum((y_true - np.mean(y_true))**2)

    print("\n---- METRICS ----")
    print(f"KDE R²     = {r2(sim_vals, kde_vals):.4f}")
    print(f"Moment R²  = {r2(sim_vals, mom_vals):.4f}")