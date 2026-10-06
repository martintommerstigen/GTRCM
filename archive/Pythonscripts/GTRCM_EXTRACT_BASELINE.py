# ============================================================
# GTRCM_EXTRACT_BASELINE.py
# ============================================================

import numpy as np

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 200
THERM = 150

NOISE = 0.04   # 👈 velg én (eller loop senere)
ALIGN = 0.3    # 👈 baseline!

EPS = 0.05

# ============================================================
# CORE MODEL
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)


def evolve(states):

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

            theta_eff = theta - EPS * ALIGN * alignment_field
            total += np.exp(1j * theta_eff) * states[j]

        total += NOISE * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states


# ============================================================
# COLLECT DATA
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
# MAIN
# ============================================================

if __name__ == "__main__":

    print("Extracting baseline distribution (align=0)...\n")

    states = np.array([random_state() for _ in range(N)])

    for _ in range(THERM):
        states = evolve(states)

    for _ in range(STEPS):
        states = evolve(states)

    theta0, r0 = collect_theta_r(states)

    np.save("theta0.npy", theta0)
    np.save("r0.npy", r0)

    print("Saved:")
    print(" - theta0.npy")
    print(" - r0.npy")