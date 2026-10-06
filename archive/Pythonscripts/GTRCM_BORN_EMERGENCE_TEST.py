# ============================================================
# GTRCM_BORN_EMERGENCE_TEST.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_ATTRACTORS = 3
DIM = 32
STEPS = 200
RUNS = 500

LAMBDA = 2.5   # ikke-lineær styrke
NOISE = 0.05   # liten støy (viktig!)

# -----------------------------
# INITIAL ATTRACTORS
# -----------------------------
attractors = np.random.randn(N_ATTRACTORS, DIM)

# normaliser
attractors /= np.linalg.norm(attractors, axis=1, keepdims=True)

# amplituder (DETTE ER "QM INPUT")
amplitudes = np.array([0.6, 0.5, 0.7])
amplitudes = amplitudes / np.linalg.norm(amplitudes)

expected_probs = amplitudes**2
expected_probs /= expected_probs.sum()

print("\nExpected (|A|^2):")
for i, p in enumerate(expected_probs):
    print(f"A{i}: {p:.3f}")

# -----------------------------
# RELATION FUNCTION
# -----------------------------
def coherence(a, b):
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    if na == 0 or nb == 0:
        return 0
    return np.dot(a, b) / (na * nb)

# -----------------------------
# ONE SIMULATION RUN
# -----------------------------
def run_sim():

    # start tilfeldig superposisjon
    state = np.random.randn(DIM)
    state /= np.linalg.norm(state)

    for _ in range(STEPS):

        # relasjonering → trekk mot attractorer
        drift = np.zeros(DIM)

        projections = []

        for i in range(N_ATTRACTORS):
            c = coherence(state, attractors[i])
            drift += c * (attractors[i] - state)

            # "amplitude influence"
            projections.append(c * amplitudes[i])

        projections = np.array(projections)

        # ikke-lineær seleksjon
        weights = projections**2
        weights /= (weights.sum() + 1e-8)

        nonlinear = np.zeros(DIM)

        for i in range(N_ATTRACTORS):
            nonlinear += weights[i] * attractors[i]

        # oppdater
        state += 0.1 * drift
        state += LAMBDA * nonlinear
        state += np.random.randn(DIM) * NOISE

        # normaliser
        n = np.linalg.norm(state)
        if n > 0:
            state /= n

    # finn nærmeste attractor
    sims = [coherence(state, a) for a in attractors]
    return np.argmax(sims)

# -----------------------------
# RUN MANY TIMES
# -----------------------------
results = np.zeros(N_ATTRACTORS)

for _ in range(RUNS):
    winner = run_sim()
    results[winner] += 1

observed = results / RUNS

# -----------------------------
# PRINT RESULTS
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
plt.title("GTRCM Emergent Probability Test")
plt.grid(alpha=0.3)
plt.show()