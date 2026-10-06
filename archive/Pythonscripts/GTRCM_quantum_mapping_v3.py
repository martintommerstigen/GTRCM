import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------

N_SYSTEMS = 3000
N_ATTRACTORS = 3
STEPS = 200

NOISE = 0.03
SELECTION_STRENGTH = 0.08

# -----------------------------
# INIT ATTRACTORS (målebase)
# -----------------------------

attractors = np.random.uniform(-1, 1, (N_ATTRACTORS, 3))
attractors = attractors / np.linalg.norm(attractors, axis=1)[:, None]

# initial amplituder (ψ)
amplitudes = np.ones(N_ATTRACTORS) / N_ATTRACTORS

# forventet QM (Born rule)
expected_probs = amplitudes**2
expected_probs /= np.sum(expected_probs)

# -----------------------------
# SIMULATION
# -----------------------------

results = []

for s in range(N_SYSTEMS):

    # tilfeldig starttilstand
    state = np.random.uniform(-1, 1, 3)

    for t in range(STEPS):

        # relasjon til attractorer (dynamikk, IKKE måling)
        alignments = np.array([
            np.dot(state, a) for a in attractors
        ])

        # GTRCM-dynamikk (ikke-lineær, men ikke QM)
        weights = np.abs(alignments)

        pull = np.zeros(3)

        for i in range(N_ATTRACTORS):
            pull += attractors[i] * weights[i]

        if np.linalg.norm(pull) > 0:
            pull = pull / np.linalg.norm(pull)

        # oppdater state
        state = state + SELECTION_STRENGTH * pull

        # viktig: støy for metastabilitet
        state += np.random.normal(0, NOISE, 3)

    # -----------------------------
    # 🔥 KVANTEMÅLING (Riktig!)
    # -----------------------------

    projections = np.array([
        np.dot(state, a) for a in attractors
    ])

    # normaliser amplituder
    norm = np.linalg.norm(projections)
    if norm > 0:
        projections = projections / norm

    # Born rule
    probs_measure = projections**2
    probs_measure /= np.sum(probs_measure)

    # sample utfallet
    winner = np.random.choice(range(N_ATTRACTORS), p=probs_measure)

    results.append(winner)

# -----------------------------
# ANALYSE
# -----------------------------

counts = np.bincount(results, minlength=N_ATTRACTORS)
probs = counts / np.sum(counts)

print("\n--- QUANTUM MAPPING TEST V3 ---\n")

for i in range(N_ATTRACTORS):
    print(f"Attractor {i}:")
    print(f"Observed : {probs[i]:.4f}")
    print(f"Expected : {expected_probs[i]:.4f}")
    print()

# -----------------------------
# PLOT
# -----------------------------

x = np.arange(N_ATTRACTORS)

plt.figure()
plt.bar(x - 0.2, probs, width=0.4, label="Observed")
plt.bar(x + 0.2, expected_probs, width=0.4, label="Expected (|ψ|²)")

plt.title("GTRCM vs Quantum Probability (V3)")
plt.xlabel("Attractor")
plt.ylabel("Probability")
plt.legend()

plt.show()