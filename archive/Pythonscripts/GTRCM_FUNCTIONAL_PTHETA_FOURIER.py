# ============================================================
# GTRCM_FUNCTIONAL_PTHETA_FOURIER.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 150
THERM = 100

NOISE = 0.02
ALIGN = 0.5

EPS = 0.05

FOURIER_ORDER = 6
BINS = 120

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
# FOURIER FIT
# ============================================================

def fit_fourier(theta, order):

    coeffs = []

    for n in range(1, order + 1):
        a_n = np.mean(np.cos(n * theta))
        coeffs.append(a_n)

    return np.array(coeffs)


def reconstruct_P(theta_grid, coeffs):

    P = np.ones_like(theta_grid)

    for n, a_n in enumerate(coeffs, start=1):
        P += a_n * np.cos(n * theta_grid)

    P /= (2 * np.pi)

    return P


# ============================================================
# INTEGRATION
# ============================================================

def compute_ratio_from_P(theta_grid, P):

    dtheta = theta_grid[1] - theta_grid[0]

    num = np.sum(np.abs(np.sin(theta_grid)) * P) * dtheta
    den = np.sum(np.abs(np.cos(theta_grid)) * P) * dtheta

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print("Running functional approximation...\n")

    states = np.array([random_state() for _ in range(N)])

    for _ in range(THERM):
        states = evolve(states, NOISE, ALIGN)

    for _ in range(STEPS):
        states = evolve(states, NOISE, ALIGN)

    theta = collect_theta(states)

    # Direct
    g_sim = compute_ratio(states)

    # Fourier fit
    coeffs = fit_fourier(theta, FOURIER_ORDER)

    theta_grid = np.linspace(-np.pi, np.pi, 1000)
    P_rec = reconstruct_P(theta_grid, coeffs)

    g_fourier = compute_ratio_from_P(theta_grid, P_rec)

    # Histogram (ground truth P)
    hist, edges = np.histogram(theta, bins=BINS, density=True)
    centers = 0.5 * (edges[:-1] + edges[1:])

    g_hist = compute_ratio_from_P(centers, hist)

    # ============================================================
    # OUTPUT
    # ============================================================

    print("---- RESULTS ----")
    print(f"g'/g (simulation) = {g_sim:.5f}")
    print(f"g'/g (histogram)  = {g_hist:.5f}")
    print(f"g'/g (fourier)    = {g_fourier:.5f}")

    # ============================================================
    # PLOTS
    # ============================================================

    plt.figure()

    plt.plot(centers, hist, label="Data P(theta)")
    plt.plot(theta_grid, P_rec, label="Fourier approx")

    plt.xlabel("theta")
    plt.ylabel("density")
    plt.title("Functional approximation of P(theta)")
    plt.legend()
    plt.grid()

    plt.show()