# ============================================================
# GTRCM_FIT_VONMISES_THETA.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i0
from scipy.optimize import curve_fit

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 150
THERM = 100

NOISE = 0.02
ALIGN = 0.4

# ============================================================
# INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# EVOLUTION (same as your weak mean-field)
# ============================================================

EPS = 0.05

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
# COLLECT THETA
# ============================================================

def collect_theta(states):

    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            thetas.append(theta)

    return np.array(thetas)

# ============================================================
# COUPLING
# ============================================================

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
# VON MISES PDF
# ============================================================

def von_mises_pdf(theta, kappa):
    return np.exp(kappa * np.cos(theta)) / (2 * np.pi * i0(kappa))

# ============================================================
# FIT
# ============================================================

def fit_von_mises(thetas):

    hist, bins = np.histogram(thetas, bins=100, density=True)
    centers = 0.5 * (bins[:-1] + bins[1:])

    popt, _ = curve_fit(von_mises_pdf, centers, hist, p0=[1.0], maxfev=10000)

    return popt[0], centers, hist

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print("Thermalizing...")

    for _ in range(THERM):
        states = evolve(states, NOISE, ALIGN)

    print("Sampling...")

    for _ in range(STEPS):
        states = evolve(states, NOISE, ALIGN)

    thetas = collect_theta(states)

    print("Fitting von Mises...")

    kappa, centers, hist = fit_von_mises(thetas)

    ratio = compute_ratio(states)

    print("\n---- RESULTS ----")
    print(f"kappa     = {kappa:.4f}")
    print(f"g'/g      = {ratio:.4f}")

    # =========================================================
    # PLOT
    # =========================================================

    x = np.linspace(-np.pi, np.pi, 500)
    pdf = von_mises_pdf(x, kappa)

    plt.figure()
    plt.hist(thetas, bins=100, density=True, alpha=0.6, label="Data")
    plt.plot(x, pdf, label=f"von Mises fit (kappa={kappa:.2f})")

    plt.title("Phase Distribution vs von Mises Fit")
    plt.xlabel("theta")
    plt.ylabel("density")
    plt.legend()
    plt.grid()

    plt.show()