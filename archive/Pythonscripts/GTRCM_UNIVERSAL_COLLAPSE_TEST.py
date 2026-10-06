# ============================================================
# GTRCM_UNIVERSAL_COLLAPSE_TEST.py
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

NOISE_VALUES = [0.01, 0.02, 0.04, 0.08]
ALIGN_VALUES = np.linspace(0.0, 1.0, 8)

EPS = 0.05
EPS_REG = 1e-3  # avoid division by zero

# ============================================================
# CORE MODEL (identisk)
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
# MEASURE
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


def compute_ratio(theta, r):

    num = np.mean(np.abs(r * np.sin(theta)))
    den = np.mean(np.abs(r * np.cos(theta)))

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    x_vals = []
    g_vals = []

    print("Testing universal collapse...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta, r = collect_theta_r(states)

            g = compute_ratio(theta, r)

            # scaling variable
            x = noise / np.sqrt(align + EPS_REG)

            print(f"noise={noise:.3f}, align={align:.3f} → x={x:.3f}, g={g:.3f}")

            x_vals.append(x)
            g_vals.append(g)

    x_vals = np.array(x_vals)
    g_vals = np.array(g_vals)

    # ============================================================
    # SORT FOR CLEAN CURVE
    # ============================================================

    idx = np.argsort(x_vals)
    x_vals = x_vals[idx]
    g_vals = g_vals[idx]

    # ============================================================
    # PLOT
    # ============================================================

    plt.figure()
    plt.scatter(x_vals, g_vals)

    # optional: smooth guide
    plt.plot(x_vals, np.tanh(2 * x_vals), linestyle='--')

    plt.xlabel("noise / sqrt(align)")
    plt.ylabel("g'/g")
    plt.title("Universal Collapse Test")
    plt.grid()

    plt.show()

    # ============================================================
    # SIMPLE FIT QUALITY
    # ============================================================

    pred = np.tanh(2 * x_vals)
    mse = np.mean((g_vals - pred)**2)

    print("\n---- COLLAPSE METRIC ----")
    print(f"MSE (tanh guide) = {mse:.6f}")