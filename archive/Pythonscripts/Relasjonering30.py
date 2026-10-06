# GTRCM_quantum_mapping.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------

N_SYSTEMS = 2000
N_ATTRACTORS = 3
STEPS = 200

NOISE = 0.05
SELECTION_STRENGTH = 0.1

# -----------------------------
# INIT ATTRACTORS
# -----------------------------

# representerer "mulige utfall"
attractors = np.random.uniform(-1, 1, (N_ATTRACTORS, 3))
attractors = attractors / np.linalg.norm(attractors, axis=1)[:,None]

# initial superposisjon (like vekter)
weights = np.ones(N_ATTRACTORS) / N_ATTRACTORS

# forventet QM sannsynlighet
expected_probs = weights**2
expected_probs /= np.sum(expected_probs)

# -----------------------------
# SIMULATION
# -----------------------------

results = []

for s in range(N_SYSTEMS):

    # tilfeldig initial tilstand
    state = np.random.uniform(-1, 1, 3)

    for t in range(STEPS):

        # relasjon til attractorer
        alignments = []

        for a in attractors:
            dot = np.dot(state, a)
            alignments.append(dot)

        alignments = np.array(alignments)

        # relasjonell styrke (GTRCM-style)
        coherence = np.abs(alignments)

        # SELEKSJON (kollapsdynamikk)
        pull = np.zeros(3)

        for i in range(N_ATTRACTORS):
            pull += attractors[i] * coherence[i]

        # normaliser
        if np.linalg.norm(pull) > 0:
            pull = pull / np.linalg.norm(pull)

        # oppdater tilstand
        state = state + SELECTION_STRENGTH * pull

        # støy (viktig for metastabilitet)
        state += np.random.normal(0, NOISE, 3)

    # final kollaps → nærmeste attractor
    distances = [np.linalg.norm(state - a) for a in attractors]
    winner = np.argmin(distances)

    results.append(winner)

# -----------------------------
# ANALYSE
# -----------------------------

counts = np.bincount(results, minlength=N_ATTRACTORS)
probs = counts / np.sum(counts)

print("\n--- QUANTUM MAPPING TEST ---\n")

for i in range(N_ATTRACTORS):
    print(f"Attractor {i}:")
    print(f"Observed : {probs[i]:.4f}")
    print(f"Expected : {expected_probs[i]:.4f}")
    print()

# -----------------------------
# PLOT
# -----------------------------

x = np.arange(N_ATTRACTORS)

plt.bar(x - 0.2, probs, width=0.4, label="Observed")
plt.bar(x + 0.2, expected_probs, width=0.4, label="Expected (|ψ|²)")

plt.title("GTRCM vs Quantum Probability")
plt.xlabel("Attractor")
plt.ylabel("Probability")
plt.legend()

plt.show()