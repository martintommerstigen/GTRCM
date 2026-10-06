# ============================================================
# GTRCM_ENTANGLEMENT_TEST.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N = 2   # qubits → 2x2 system
DIM = N * N
RUNS = 4000

NOISE_SCALE = 0.7

# -----------------------------
# BASIS INDEX
# |00>, |01>, |10>, |11>
# -----------------------------
def idx(a, b):
    return a * N + b

# -----------------------------
# ENTANGLED STATE (Bell)
# -----------------------------
def bell_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[idx(0, 0)] = 1 / np.sqrt(2)
    psi[idx(1, 1)] = 1 / np.sqrt(2)
    return psi

# -----------------------------
# ENVIRONMENT
# -----------------------------
def generate_env():
    return np.random.randn(DIM) * NOISE_SCALE

# -----------------------------
# RELASJONELL INTERFERENS (SOFT / BALANCED)
# -----------------------------
def relational_amplitudes(state, env):
    A = np.zeros(DIM, dtype=complex)

    for i in range(DIM):
        total = 0 + 0j

        for j in range(DIM):
            ai, bi = divmod(i, N)
            aj, bj = divmod(j, N)

            # 🔥 MYK RELASJONERING
            same_a = 1.0 if ai == aj else -1.0
            same_b = 1.0 if bi == bj else -1.0

            # Kobler de to subsystemene
            correlation = same_a * same_b

            # 🔥 MYK INTERFERENS (ikke rigid låsing)
            phase = np.exp(1j * env[i] * correlation * 0.5)

            total += state[j] * phase

        A[i] = total

    return A

# -----------------------------
# DETERMINISTISK KOLLAPS
# -----------------------------
def collapse(state):
    env = generate_env()
    A = relational_amplitudes(state, env)
    I = np.abs(A)**2

    # bryt perfekt symmetri minimalt
    I += 1e-12 * np.arange(DIM)

    winner = np.argmax(I)

    a = winner // N
    b = winner % N

    return a, b

# -----------------------------
# EXPERIMENT
# -----------------------------
def run():
    joint_counts = np.zeros((N, N))

    for _ in range(RUNS):
        state = bell_state()
        a, b = collapse(state)
        joint_counts[a, b] += 1

    joint_probs = joint_counts / RUNS

    print("\nJoint probabilities:")
    print(joint_probs)

    return joint_probs

# -----------------------------
# MAIN
# -----------------------------
joint = run()

# -----------------------------
# PLOT
# -----------------------------
plt.imshow(joint, cmap='viridis')
plt.colorbar()
plt.title("Joint Measurement Distribution")
plt.xlabel("Qubit B")
plt.ylabel("Qubit A")
plt.show()