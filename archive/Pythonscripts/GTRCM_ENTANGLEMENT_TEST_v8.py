# ============================================================
# GTRCM_ENTANGLEMENT_TEST_v8.py
# ============================================================
#
# HISTORIKK:
#
# v1: Statisk → uniform
# v2: Interferens → fortsatt uniform
# v3: Kollaps → klassisk degenerasjon
# v4: Dynamikk → svak struktur
# v5: Shared field → korrelasjon
# v6: Memory → stabilisering uten seleksjon
# v7: Fase-bias → for svak effekt
#
# v8 (DENNE):
# - 🔥 Amplitude-seleksjon (ikke fase!)
# → muliggjør ekte dominans / kollaps-lignende struktur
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
STEPS = 25
PHASE_SCALE = 0.4
MEMORY = 0.9
ALIGNMENT_STRENGTH = 0.08   # ↑ litt sterkere nå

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
# EVOLUTION (KORREKT MODELL)
# ------------------------------------------------------------

def evolve(state, prev_env):
    env = MEMORY * prev_env + (1 - MEMORY) * np.random.randn(N)

    new_state = np.zeros(DIM, dtype=complex)

    # --- INTERFERENS / DYNAMIKK ---
    for i in range(DIM):
        total = 0+0j
        ai, bi = divmod(i, N)

        for j in range(DIM):
            aj, bj = divmod(j, N)

            same_a = 1 if ai == aj else -1
            same_b = 1 if bi == bj else -1
            correlation = same_a * same_b

            phase_A = env[ai] - env[aj]
            phase_B = env[bi] - env[bj]

            phase = np.exp(1j * (phase_A + phase_B) * correlation * PHASE_SCALE)

            total += state[j] * phase

        new_state[i] = total

    # --- 🔥 AMPLITUDE-SELEKSJON (KRITISK) ---
    for i in range(DIM):
        ai, bi = divmod(i, N)
        alignment = 1 if ai == bi else -1

        if alignment == 1:
            new_state[i] *= (1 + ALIGNMENT_STRENGTH)
        else:
            new_state[i] *= (1 - ALIGNMENT_STRENGTH)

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
        env = np.random.randn(N)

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
    plt.title("Joint Measurement Distribution (Amplitude Selection)")
    plt.xlabel("Qubit B")
    plt.ylabel("Qubit A")
    plt.show()

# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__ == "__main__":
    joint = run()
    plot(joint)