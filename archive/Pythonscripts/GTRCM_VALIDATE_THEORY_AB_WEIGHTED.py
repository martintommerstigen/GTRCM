# ============================================================
# GTRCM_VALIDATE_THEORY_AB_WEIGHTED.py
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
# DATA EXTRACTION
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
# THEORY (R-WEIGHTED)
# ============================================================

def compute_AB_weighted(theta, r, noise, align):

    # r-vektede momenter
    r_mean = np.mean(r)

    C1 = np.mean(r * np.cos(theta)) / r_mean
    C2 = np.mean(r * np.cos(2 * theta)) / r_mean

    D = noise**2

    A = EPS * align * C1 / D
    B = EPS * align * C2 / (2 * D)

    # stabilisering (mindre aggressiv nå)
    A = np.clip(A, -30, 30)
    B = np.clip(B, -30, 30)

    return A, B


def compute_ratio_from_AB(A, B):

    theta_grid = np.linspace(-np.pi, np.pi, 3000)

    V = A * np.cos(theta_grid) + B * np.cos(2 * theta_grid)
    V -= np.max(V)

    P = np.exp(V)
    P /= np.trapezoid(P, theta_grid)

    num = np.trapezoid(np.abs(np.sin(theta_grid)) * P, theta_grid)
    den = np.trapezoid(np.abs(np.cos(theta_grid)) * P, theta_grid)

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    sim_vals = []
    theory_vals = []

    print("Running r-weighted theory validation...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta, r = collect_theta_r(states)

            g_sim = compute_ratio(states)

            A, B = compute_AB_weighted(theta, r, noise, align)
            g_theory = compute_ratio_from_AB(A, B)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, theory={g_theory:.3f}, "
                  f"A={A:.3f}, B={B:.3f}")

            sim_vals.append(g_sim)
            theory_vals.append(g_theory)

    sim_vals = np.array(sim_vals)
    theory_vals = np.array(theory_vals)

    # ============================================================
    # PLOT
    # ============================================================

    plt.figure()
    plt.scatter(sim_vals, theory_vals)
    plt.plot([0, 1], [0, 1], 'k--')

    plt.xlabel("Simulation g'/g")
    plt.ylabel("Theory g'/g (r-weighted)")
    plt.title("r-weighted Theory vs Simulation")
    plt.grid()

    plt.show()

    # ============================================================
    # METRICS
    # ============================================================

    mse = np.mean((sim_vals - theory_vals)**2)
    r2 = 1 - np.sum((sim_vals - theory_vals)**2) / np.sum((sim_vals - np.mean(sim_vals))**2)

    print("\n---- RESULTS ----")
    print(f"MSE = {mse:.6f}")
    print(f"R²  = {r2:.6f}")