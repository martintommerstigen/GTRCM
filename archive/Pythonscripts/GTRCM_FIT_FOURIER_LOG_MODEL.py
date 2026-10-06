# ============================================================
# GTRCM_FIT_FOURIER_LOG_MODEL.py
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
# LOG-FOURIER FIT
# ============================================================

def fit_log_fourier(theta):

    hist, edges = np.histogram(theta, bins=120, density=True)
    centers = 0.5 * (edges[:-1] + edges[1:])

    # Unngå log(0)
    mask = hist > 1e-6
    centers = centers[mask]
    hist = hist[mask]

    log_hist = np.log(hist)

    popt, _ = curve_fit(
        lambda x, A, B, C: A*np.cos(x) + B*np.cos(2*x) + C,
        centers,
        log_hist,
        p0=[1.0, 0.1, 0.0],
        maxfev=20000
    )

    A, B, C = popt
    return A, B


def compute_ratio_from_fourier(A, B):

    theta_grid = np.linspace(-np.pi, np.pi, 3000)

    P = np.exp(A * np.cos(theta_grid) + B * np.cos(2 * theta_grid))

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

    print("Running LOG-Fourier fit...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta = collect_theta(states)

            g_sim = compute_ratio(states)

            A, B = fit_log_fourier(theta)
            g_model = compute_ratio_from_fourier(A, B)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, model={g_model:.3f}, "
                  f"A={A:.3f}, B={B:.3f}")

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
    plt.ylabel("Log-Fourier model g'/g")
    plt.title("Log-Fourier Model vs Simulation")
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