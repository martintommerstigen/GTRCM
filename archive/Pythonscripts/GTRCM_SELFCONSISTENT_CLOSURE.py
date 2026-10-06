# ============================================================
# GTRCM_SELFCONSISTENT_CLOSURE.py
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


def compute_ratio(theta, r):

    num = np.mean(np.abs(r * np.sin(theta)))
    den = np.mean(np.abs(r * np.cos(theta)))

    return num / den


# ============================================================
# SELF-CONSISTENT THEORY
# ============================================================

def solve_self_consistent_M(theta, r, align, noise):

    # baseline moments
    def compute_M(M):

        theta_eff = theta - EPS * align * M
        return np.mean(r * np.sin(theta_eff))

    # fixed-point iteration
    M = 0.0

    for _ in range(100):
        M_new = compute_M(M)
        if abs(M_new - M) < 1e-6:
            break
        M = M_new

    return M


def compute_ratio_selfconsistent(theta, r, M, align):

    theta_eff = theta - EPS * align * M

    num = np.mean(np.abs(r * np.sin(theta_eff)))
    den = np.mean(np.abs(r * np.cos(theta_eff)))

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    sim_vals = []
    theory_vals = []

    print("Running self-consistent closure...\n")

    for noise in NOISE_VALUES:
        for align in ALIGN_VALUES:

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            for _ in range(STEPS):
                states = evolve(states, noise, align)

            theta, r = collect_theta_r(states)

            g_sim = compute_ratio(theta, r)

            # self-consistent M
            M = solve_self_consistent_M(theta, r, align, noise)

            # theory ratio
            g_theory = compute_ratio_selfconsistent(theta, r, M, align)

            print(f"noise={noise:.3f}, align={align:.3f} → "
                  f"sim={g_sim:.3f}, theory={g_theory:.3f}, M={M:.3f}")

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
    plt.ylabel("Theory g'/g (self-consistent)")
    plt.title("Self-consistent Closure vs Simulation")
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