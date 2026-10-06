# ============================================================
# GTRCM_INTERFERENCE_COLLAPSE.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_STATES = 3
RUNS = 3000

NOISE_SCALE = 0.8

# -----------------------------
# STATE
# -----------------------------
def generate_state():
    psi = np.random.randn(N_STATES) + 1j*np.random.randn(N_STATES)
    psi /= np.linalg.norm(psi)
    return psi

# -----------------------------
# ENVIRONMENT
# -----------------------------
def generate_environment():
    return np.random.randn(N_STATES) * NOISE_SCALE

# -----------------------------
# INTERFERENS
# -----------------------------
def interference_amplitudes(state, env):
    A = np.zeros(N_STATES, dtype=complex)

    for i in range(N_STATES):
        total = 0+0j
        for j in range(N_STATES):
            phase = np.exp(1j * env[i] * (j+1))
            total += state[j] * phase

        A[i] = total

    return A

# -----------------------------
# DETERMINISTISK KOLLAPS
# -----------------------------
def collapse(state):

    env = generate_environment()

    A = interference_amplitudes(state, env)

    # intensitet
    I = np.abs(A)**2

    # liten asymmetri (kritisk)
    I += 1e-12 * np.arange(N_STATES)

    return np.argmax(I)

# -----------------------------
# EXPERIMENT
# -----------------------------
def run_experiment():
    counts = np.zeros(N_STATES)
    expected_acc = np.zeros(N_STATES)

    for _ in range(RUNS):
        state = generate_state()

        expected_acc += np.abs(state)**2

        winner = collapse(state)
        counts[winner] += 1

    expected = expected_acc / RUNS
    observed = counts / RUNS

    return expected, observed

# -----------------------------
# MAIN
# -----------------------------
expected, observed = run_experiment()

print("\nExpected (|A|^2):")
for i, v in enumerate(expected):
    print(f"A{i}: {v:.3f}")

print("\nObserved (interference collapse):")
for i, v in enumerate(observed):
    print(f"A{i}: {v:.3f}")

# -----------------------------
# PLOT
# -----------------------------
labels = [f"A{i}" for i in range(N_STATES)]
x = np.arange(N_STATES)

plt.figure(figsize=(8,5))
plt.bar(x - 0.15, expected, width=0.3, label="Expected (|A|^2)")
plt.bar(x + 0.15, observed, width=0.3, label="Observed")

plt.xticks(x, labels)
plt.ylabel("Probability")
plt.title("GTRCM Interference-Based Collapse")
plt.legend()
plt.tight_layout()
plt.show()