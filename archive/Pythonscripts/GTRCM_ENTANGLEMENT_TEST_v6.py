# ============================================================
# GTRCM_ENTANGLEMENT_TEST_v6.py
# ============================================================
#
# HISTORIKK:
#
# v1:
# - Statisk Bell state → uniform
#
# v2:
# - Interferens → fortsatt statisk
#
# v3:
# - Kollapsstruktur → klassisk degenerasjon
#
# v4:
# - Iterativ dynamikk → litt struktur
#
# v5:
# - Shared environment → korrelasjon oppstår
#   MEN: fortsatt ustabil (nesten uniform)
#
# v6 (DENNE):
# - 🔥 FELT MED MINNE (non-Markovian)
# - stabilisering av fase-koherens
# → dette er første modell som KAN gi ekte entanglement-struktur
#
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------

N = 2
DIM = N * N
RUNS = 4000
STEPS = 25          # ↑ mer tid → mer struktur
PHASE_SCALE = 0.4
MEMORY = 0.9        # 🔥 feltets treghet (kritisk parameter)

# ------------------------------------------------------------
# INDEXERING
# ------------------------------------------------------------

def idx(a, b):
    return a * N + b

# ------------------------------------------------------------
# INITIAL STATE (Bell)
# ------------------------------------------------------------

def bell_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[idx(0,0)] = 1/np.sqrt(2)
    psi[idx(1,1)] = 1/np.sqrt(2)
    return psi

# ------------------------------------------------------------
# EVOLUTION (MED FELT-MINNE)
# ------------------------------------------------------------

def evolve(state, prev_env):
    # 🔥 non-Markovian felt
    env = MEMORY * prev_env + (1 - MEMORY) * np.random.randn(N)

    new_state = np.zeros(DIM, dtype=complex)

    for i in range(DIM):
        total = 0+0j
        ai, bi = divmod(i, N)

        for j in range(DIM):
            aj, bj = divmod(j, N)

            # Relasjonell struktur
            same_a = 1 if ai == aj else -1
            same_b = 1 if bi == bj else -1
            correlation = same_a * same_b

            # Felles felt → ekte kobling
            phase_A = env[ai] - env[aj]
            phase_B = env[bi] - env[bj]

            phase = np.exp(1j * (phase_A + phase_B) * correlation * PHASE_SCALE)

            total += state[j] * phase

        new_state[i] = total

    # Normalisering
    new_state /= np.linalg.norm(new_state)

    return new_state, env

# ------------------------------------------------------------
# COLLAPSE (Born rule)
# ------------------------------------------------------------

def collapse(state):
    probs = np.abs(state)**2
    probs /= np.sum(probs)

    choice = np.random.choice(DIM, p=probs)

    a = choice // N
    b = choice % N

    return a, b

# ------------------------------------------------------------
# RUN EXPERIMENT
# ------------------------------------------------------------

def run():
    joint_counts = np.zeros((N, N))

    for _ in range(RUNS):
        state = bell_state()

        # initialt felt
        env = np.random.randn(N)

        # 🔥 dynamikk med minne
        for _ in range(STEPS):
            state, env = evolve(state, env)

        a, b = collapse(state)
        joint_counts[a, b] += 1

    joint_probs = joint_counts / RUNS

    print("\nJoint probabilities:")
    print(joint_probs)

    return joint_probs

# ------------------------------------------------------------
# VISUALISERING
# ------------------------------------------------------------

def plot(joint):
    plt.imshow(joint, cmap='viridis')
    plt.colorbar()
    plt.title("Joint Measurement Distribution (Memory Field)")
    plt.xlabel("Qubit B")
    plt.ylabel("Qubit A")
    plt.show()

# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__ == "__main__":
    joint = run()
    plot(joint)