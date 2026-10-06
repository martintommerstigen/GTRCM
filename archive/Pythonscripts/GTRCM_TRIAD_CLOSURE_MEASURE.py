# ============================================================
# GTRCM_TRIAD_CLOSURE_MEASURE.py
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

NOISE = 0.04
ALIGN = 0.5

EPS = 0.05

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
# TRIAD MEASUREMENT
# ============================================================

def collect_phi(states, nsamples=5000):

    phi_vals = []

    for _ in range(nsamples):

        i, j, k = np.random.choice(len(states), 3, replace=False)

        sij = np.vdot(states[i], states[j])
        sik = np.vdot(states[i], states[k])
        skj = np.vdot(states[k], states[j])

        theta_ij = np.angle(sij)
        theta_ik = np.angle(sik)
        theta_kj = np.angle(skj)

        phi = theta_ik + theta_kj - theta_ij

        # wrap to [-pi, pi]
        phi = (phi + np.pi) % (2*np.pi) - np.pi

        phi_vals.append(phi)

    return np.array(phi_vals)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print("Measuring triad closure...\n")

    states = np.array([random_state() for _ in range(N)])

    for _ in range(THERM):
        states = evolve(states, NOISE, ALIGN)

    all_phi = []

    for _ in range(STEPS):
        states = evolve(states, NOISE, ALIGN)
        phi = collect_phi(states, nsamples=2000)
        all_phi.append(phi)

    phi = np.concatenate(all_phi)

    # ============================================================
    # PLOT
    # ============================================================

    plt.figure()
    plt.hist(phi, bins=80, density=True)
    plt.xlabel("phi = θ_ik + θ_kj - θ_ij")
    plt.ylabel("density")
    plt.title("Triad closure distribution")
    plt.grid()
    plt.show()

    # ============================================================
    # STATS
    # ============================================================

    mean = np.mean(phi)
    std = np.std(phi)

    print("\n---- TRIAD STATS ----")
    print(f"mean(phi) = {mean:.6f}")
    print(f"std(phi)  = {std:.6f}")