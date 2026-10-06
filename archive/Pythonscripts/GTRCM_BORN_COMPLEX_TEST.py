# ============================================================
# GTRCM_BORN_COMPLEX_TEST.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_ATTRACTORS = 3
DIM = 32
STEPS = 300
RUNS = 800

LAMBDA = 1.5
NOISE = 0.02

# -----------------------------
# INITIAL ATTRACTORS (complex)
# -----------------------------
attractors = np.random.randn(N_ATTRACTORS, DIM) + 1j*np.random.randn(N_ATTRACTORS, DIM)
attractors /= np.linalg.norm(attractors, axis=1, keepdims=True)

# amplituder (QM-like input)
amplitudes = np.array([0.6, 0.5, 0.7])
amplitudes = amplitudes / np.linalg.norm(amplitudes)

expected_probs = amplitudes**2
expected_probs /= expected_probs.sum()

print("\nExpected (|A|^2):")
for i, p in enumerate(expected_probs):
    print(f"A{i}: {p:.3f}")

# -----------------------------
# RELATION FUNCTION (complex)
# -----------------------------
def coherence(a, b):
    return np.vdot(a, b)  # viktig: kompleks indreprodukt

# -----------------------------
# ONE SIMULATION
# -----------------------------
def run_sim():

    # start tilfeldig kompleks tilstand
    state = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    state /= np.linalg.norm(state)

    for _ in range(STEPS):

        drift = np.zeros(DIM, dtype=complex)

        projections = []

        for i in range(N_ATTRACTORS):
            c = coherence(state, attractors[i])
            drift += c * (attractors[i] - state)

            # behold kompleks amplitude
            projections.append(c * amplitudes[i])

        projections = np.array(projections)

        # 🔥 HER ER FORSKJELLEN:
        # summer kompleks før kvadrering (interferens)
        total = np.sum(projections)

        weights = np.abs(projections)**2
        weights /= (np.sum(weights) + 1e-10)

        nonlinear = np.zeros(DIM, dtype=complex)

        for i in range(N_ATTRACTORS):
            nonlinear += weights[i] * attractors[i]

        # oppdater
        state += 0.05 * drift
        state += LAMBDA * nonlinear
        state += (np.random.randn(DIM) + 1j*np.random.randn(DIM)) * NOISE

        # normaliser
        n = np.linalg.norm(state)
        if n > 0:
            state /= n

    # finn nærmeste attractor
    sims = [np.abs(coherence(state, a)) for a in attractors]
    return np.argmax(sims)

# -----------------------------
# RUN
# -----------------------------
results = np.zeros(N_ATTRACTORS)

for _ in range(RUNS):
    winner = run_sim()
    results[winner] += 1

observed = results / RUNS

# -----------------------------
# PRINT
# -----------------------------
print("\nObserved:")
for i, p in enumerate(observed):
    print(f"A{i}: {p:.3f}")

# -----------------------------
# PLOT
# -----------------------------
x = np.arange(N_ATTRACTORS)

plt.figure(figsize=(8,5))
plt.bar(x - 0.2, expected_probs, width=0.4, label="Expected |A|^2")
plt.bar(x + 0.2, observed, width=0.4, label="Observed")
plt.xticks(x, [f"A{i}" for i in range(N_ATTRACTORS)])
plt.legend()
plt.title("GTRCM Complex Relational Probability Test")
plt.grid(alpha=0.3)
plt.show()