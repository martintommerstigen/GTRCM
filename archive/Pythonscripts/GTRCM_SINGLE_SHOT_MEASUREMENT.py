# ============================================================
# GTRCM_SINGLE_SHOT_MEASUREMENT.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_STATES = 3
DIM = 64
RUNS = 2000

NOISE_SCALE = 0.5

# -----------------------------
# STATE (analog til amplituder)
# -----------------------------
def generate_state():
    psi = np.random.randn(N_STATES) + 1j*np.random.randn(N_STATES)
    psi /= np.linalg.norm(psi)
    return psi

# -----------------------------
# RELASJONERING
# -----------------------------
def relational_coherence(state, environment):
    """
    Dette er din 'tanh(dot + bias)' i ren form
    """
    val = np.tanh(np.dot(environment, state))
    return np.abs(val)

# -----------------------------
# ENVIRONMENT GENERATOR
# -----------------------------
def generate_environment():
    env = np.random.randn(N_STATES) * NOISE_SCALE
    return env

# -----------------------------
# SINGLE MEASUREMENT EVENT
# -----------------------------
def measure(state):
    """
    Ingen tidsutvikling
    Ingen læring
    Kun relasjon → seleksjon
    """

    env = generate_environment()

    coherences = np.zeros(N_STATES)

    for i in range(N_STATES):
        basis_vec = np.zeros(N_STATES, dtype=complex)
        basis_vec[i] = 1.0

        # projiser state på basis
        projection = np.vdot(basis_vec, state)

        # relasjonering med miljø
        coherences[i] = relational_coherence(
            np.array([projection]),
            np.array([env[i]])
        )

    # -----------------------------
    # 🔥 KRITISK: KONKURRANSE
    # -----------------------------
    # ikke random.choice direkte
    # men "soft competition"
    total = np.sum(coherences)
    if total == 0:
        probs = np.ones(N_STATES) / N_STATES
    else:
        probs = coherences / total

    # faktisk utfall
    winner = np.random.choice(np.arange(N_STATES), p=probs)

    return winner

# -----------------------------
# EXPERIMENT
# -----------------------------
def run_experiment():
    counts = np.zeros(N_STATES)
    expected_acc = np.zeros(N_STATES)

    for _ in range(RUNS):
        state = generate_state()

        # forventet (Born)
        expected_acc += np.abs(state)**2

        # måling
        winner = measure(state)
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

print("\nObserved:")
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
plt.title("GTRCM Single-Shot Measurement")
plt.legend()
plt.tight_layout()
plt.show()