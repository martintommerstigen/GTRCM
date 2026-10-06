# ============================================================
# GTRCM_DERIVE_G_FROM_PTHETA.py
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
ALIGN = 0.4

EPS = 0.05

# ============================================================
# INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# EVOLUTION
# ============================================================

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
# COLLECT DATA
# ============================================================

def collect_theta(states):

    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            thetas.append(theta)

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

    # =========================================================
    # HISTOGRAM = P(theta)
    # =========================================================

    bins = 200
    hist, edges = np.histogram(thetas, bins=bins, density=True)

    centers = 0.5 * (edges[:-1] + edges[1:])
    dtheta = centers[1] - centers[0]

    P = hist

    # =========================================================
    # COMPUTE g'/g FROM P(theta)
    # =========================================================

    num = np.sum(np.abs(np.sin(centers)) * P) * dtheta
    den = np.sum(np.abs(np.cos(centers)) * P) * dtheta

    ratio_from_P = num / den

    # =========================================================
    # DIRECT MEASUREMENT
    # =========================================================

    ratio_direct = compute_ratio(states)

    # =========================================================
    # OUTPUT
    # =========================================================

    print("\n---- RESULTS ----")
    print(f"g'/g (direct)   = {ratio_direct:.5f}")
    print(f"g'/g (from P)   = {ratio_from_P:.5f}")
    print(f"difference      = {abs(ratio_direct - ratio_from_P):.5f}")

    # =========================================================
    # PLOT
    # =========================================================

    plt.figure()
    plt.plot(centers, P)
    plt.title("Measured Phase Distribution P(theta)")
    plt.xlabel("theta")
    plt.ylabel("density")
    plt.grid()

    plt.show()