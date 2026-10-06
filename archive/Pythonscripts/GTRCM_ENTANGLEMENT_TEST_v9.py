# ============================================================
# GTRCM_ENTANGLEMENT_TEST_v9.py
# ============================================================
#
# FORMÅL:
# 🔥 Bryte faktoriserbarhet → muliggjøre ekte entanglement
#
# METODE:
# - Direkte amplitude-kobling mellom tilstander
# - Ikke-mediert via miljø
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

COUPLING = 0.15   # 🔥 styrke på ikke-lokal kobling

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
# 🔥 CORE: NON-FACTORIZABLE EVOLUTION
# ------------------------------------------------------------

def evolve(state):
    new_state = np.zeros(DIM, dtype=complex)

    for i in range(DIM):
        ai, bi = divmod(i, N)

        total = 0+0j

        for j in range(DIM):
            aj, bj = divmod(j, N)

            # standard liten "blanding"
            phase = np.exp(1j * np.random.randn() * 0.2)
            total += state[j] * phase

        # 🔥 KRITISK: DIREKTE KOBLING
        if ai == bi:
            # diagonal kobling (00 ↔ 11)
            partner = idx(1-ai, 1-bi)
            total += COUPLING * state[partner]

        else:
            # anti-diagonal kobling (01 ↔ 10)
            partner = idx(1-ai, 1-bi)
            total += COUPLING * state[partner]

        new_state[i] = total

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

    for _ in range(RUNS):
        state = bell_state()

        for _ in range(STEPS):
            state = evolve(state)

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
    plt.title("Joint Distribution (Non-Factorizable Dynamics)")
    plt.xlabel("Qubit B")
    plt.ylabel("Qubit A")
    plt.show()

# ------------------------------------------------------------

if __name__ == "__main__":
    joint = run()
    plot(joint)