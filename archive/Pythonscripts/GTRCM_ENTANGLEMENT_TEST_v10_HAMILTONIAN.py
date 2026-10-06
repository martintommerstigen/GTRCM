# ============================================================
# GTRCM_ENTANGLEMENT_TEST_v10_HAMILTONIAN.py
# ============================================================
#
# FORMÅL:
# 🔥 Generere entanglement via generator-basert relasjonering
#
# METODE:
# - Relasjonering → Hamiltonian H
# - Evolusjon: s → s - iH s
# - Ingen tilfeldig mixing (bevarer koherens)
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

COUPLING = 0.2   # styrke på relasjon (Hamiltonian)

# ------------------------------------------------------------

def idx(a, b):
    return a * N + b

# ------------------------------------------------------------

def bell_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[idx(0,0)] = 1/np.sqrt(2)
    psi[idx(1,1)] = 1/np.sqrt(2)
    return psi

# ------------------------------------------------------------
# 🔥 CORE: HAMILTONIAN EVOLUTION
# ------------------------------------------------------------

def build_hamiltonian():
    H = np.zeros((DIM, DIM), dtype=complex)

    for i in range(DIM):
        ai, bi = divmod(i, N)

        partner = idx(1-ai, 1-bi)

        # symmetrisk kobling (Hermitisk)
        H[i, partner] = COUPLING
        H[partner, i] = COUPLING

    return H

# ------------------------------------------------------------

def evolve(state, H):

    # 🔥 generator-basert oppdatering (førsteordens)
    new_state = state - 1j * (H @ state)

    # normaliser (approksimerer unitær evolusjon)
    new_state /= np.linalg.norm(new_state)

    return new_state

# ------------------------------------------------------------

def collapse(state):
    probs = np.abs(state)**2
    probs /= np.sum(probs)

    choice = np.random.choice(DIM, p=probs)

    a = choice // N
    b = choice % N

    return a, b

# ------------------------------------------------------------

def run():
    joint_counts = np.zeros((N, N))

    H = build_hamiltonian()

    for _ in range(RUNS):
        state = bell_state()

        for _ in range(STEPS):
            state = evolve(state, H)

        a, b = collapse(state)
        joint_counts[a, b] += 1

    joint_probs = joint_counts / RUNS

    print("\nJoint probabilities:")
    print(joint_probs)

    return joint_probs

# ------------------------------------------------------------

def plot(joint):
    plt.imshow(joint, cmap='viridis')
    plt.colorbar()
    plt.title("Joint Distribution (Hamiltonian Relational Dynamics)")
    plt.xlabel("Qubit B")
    plt.ylabel("Qubit A")
    plt.show()

# ------------------------------------------------------------

if __name__ == "__main__":
    joint = run()
    plot(joint)