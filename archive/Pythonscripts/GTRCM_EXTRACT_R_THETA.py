# ============================================================
# GTRCM_EXTRACT_R_THETA.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 200
THERM = 100

NOISE = 0.04
ALIGN = 0.5

EPS = 0.05

NBINS = 60

# ============================================================
# CORE MODEL (samme som før)
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)


def evolve(states, noise, align_strength):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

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

        total = np.zeros(DIM, dtype=complex)

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)

            theta_eff = theta - EPS * align_strength * alignment_field
            total += np.exp(1j * theta_eff) * states[j]

        total += noise * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states


# ============================================================
# DATA COLLECTION
# ============================================================

def collect_theta_r(states):

    thetas = []
    rs = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            thetas.append(np.angle(overlap))
            rs.append(np.abs(overlap))

    return np.array(thetas), np.array(rs)


# ============================================================
# ESTIMATE R(theta)
# ============================================================

def estimate_R_theta(theta, r, nbins=50):

    bins = np.linspace(-np.pi, np.pi, nbins+1)
    centers = 0.5 * (bins[:-1] + bins[1:])

    R = np.zeros(nbins)
    counts = np.zeros(nbins)

    for t, rv in zip(theta, r):
        idx = np.searchsorted(bins, t) - 1
        if 0 <= idx < nbins:
            R[idx] += rv
            counts[idx] += 1

    mask = counts > 0
    R[mask] /= counts[mask]

    return centers, R


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print("Extracting R(theta)...\n")

    states = np.array([random_state() for _ in range(N)])

    for _ in range(THERM):
        states = evolve(states, NOISE, ALIGN)

    all_theta = []
    all_r = []

    for _ in range(STEPS):
        states = evolve(states, NOISE, ALIGN)
        theta, r = collect_theta_r(states)
        all_theta.append(theta)
        all_r.append(r)

    theta = np.concatenate(all_theta)
    r = np.concatenate(all_r)

    theta_grid, R_theta = estimate_R_theta(theta, r, NBINS)

    # ============================================================
    # SAVE
    # ============================================================

    np.save("theta_grid.npy", theta_grid)
    np.save("R_theta.npy", R_theta)

    print("Saved:")
    print(" - theta_grid.npy")
    print(" - R_theta.npy")

    # ============================================================
    # PLOT
    # ============================================================

    plt.figure()
    plt.plot(theta_grid, R_theta, 'o-')
    plt.xlabel("theta")
    plt.ylabel("R(theta) = E[r | theta]")
    plt.title("Extracted R(theta) from simulation")
    plt.grid()
    plt.show()