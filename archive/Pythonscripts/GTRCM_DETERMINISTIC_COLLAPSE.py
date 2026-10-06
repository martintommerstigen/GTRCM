# ============================================================
# GTRCM_DETERMINISTIC_COLLAPSE.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_STATES = 3
RUNS = 2000

STEPS = 25
DT = 0.1

NOISE_SCALE = 0.3
INSTABILITY = 1.8   # 🔥 hvor hardt systemet forsterker forskjeller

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
# RELASJONERING
# -----------------------------
def coherence(amplitude, env):
    val = np.tanh(np.real(amplitude) * env)
    return abs(val)

# -----------------------------
# DYNAMISK KONKURRANSE
# -----------------------------
def collapse_dynamics(state):

    env = generate_environment()

    # startverdier
    x = np.zeros(N_STATES)

    for i in range(N_STATES):
        x[i] = coherence(state[i], env[i])

    # normaliser
    x = x / np.sum(x)

    # -----------------------------
    # 🔥 dynamisk ustabilitet
    # -----------------------------
    for _ in range(STEPS):

        dx = np.zeros_like(x)

        for i in range(N_STATES):
            growth = x[i] * (1 - x[i])  # logistisk vekst

            competition = 0
            for j in range(N_STATES):
                if i != j:
                    competition += x[j]

            dx[i] = growth - INSTABILITY * x[i] * competition

        # oppdater
        x += DT * dx

        # små numeriske stabiliseringer
        x = np.clip(x, 1e-9, None)
        x /= np.sum(x)

    # -----------------------------
    # vinner = største attractor
    # -----------------------------
    return np.argmax(x)

# -----------------------------
# EXPERIMENT
# -----------------------------
def run_experiment():
    counts = np.zeros(N_STATES)
    expected_acc = np.zeros(N_STATES)

    for _ in range(RUNS):
        state = generate_state()

        expected_acc += np.abs(state)**2

        winner = collapse_dynamics(state)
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

print("\nObserved (deterministic collapse):")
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
plt.title("GTRCM Deterministic Collapse (No Sampling)")
plt.legend()
plt.tight_layout()
plt.show()