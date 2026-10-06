# ============================================================
# GTRCM_FIT_EFFECTIVE_POTENTIAL.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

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
# DATA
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
# EFFECTIVE MODEL
# ============================================================

def potential_model(theta, alpha, beta):
    return np.exp(-alpha * theta**2 - beta * theta**4)


def fit_potential(theta):

    hist, edges = np.histogram(theta, bins=100, density=True)
    centers = 0.5 * (edges[:-1] + edges[1:])

    mask = hist > 1e-6
    centers = centers[mask]
    hist = hist[mask]

    popt, _ = curve_fit(
        lambda x, a, b: potential_model(x, a, b),
        centers,
        hist,
        p0=[1.0, 0.1],
        maxfev=10000
    )

    return popt


def compute_ratio_from_model(alpha, beta):

    theta_grid = np.linspace(-np.pi, np.pi, 2000)

    P = potential_model(theta_grid, alpha, beta)

    # NORMALISERING (fix)
    P /= np.trapezoid(P, theta_grid)

    num = np.trapezoid(np.abs(np.sin(theta_grid)) * P, theta_grid)
    den = np.trapezoid(np.abs(np.cos(theta_grid)) * P, theta_grid)

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    sim_vals = []
    model_vals = []

    print("Running effective potential fit...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta = collect_theta(states)

            g_sim = compute_ratio(states)

            alpha, beta = fit_potential(theta)
            g_model = compute_ratio_from_model(alpha, beta)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, model={g_model:.3f}, "
                  f"alpha={alpha:.3f}, beta={beta:.3f}")

            sim_vals.append(g_sim)
            model_vals.append(g_model)

    sim_vals = np.array(sim_vals)
    model_vals = np.array(model_vals)

    # ============================================================
    # PLOT
    # ============================================================

    plt.figure()
    plt.scatter(sim_vals, model_vals)
    plt.plot([0, 1], [0, 1], 'k--')

    plt.xlabel("Simulation g'/g")
    plt.ylabel("Model g'/g")
    plt.title("Effective Potential Model vs Simulation")
    plt.grid()

    plt.show()

    # ============================================================
    # METRICS
    # ============================================================

    mse = np.mean((sim_vals - model_vals)**2)
    r2 = 1 - np.sum((sim_vals - model_vals)**2) / np.sum((sim_vals - np.mean(sim_vals))**2)

    print("\n---- RESULTS ----")
    print(f"MSE = {mse:.6f}")
    print(f"R²  = {r2:.6f}")