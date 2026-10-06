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
TEMPERATURE = 1.5   # viktig: styrer "kvante-støy"

# -----------------------------
# INIT ATTRACTORS
# -----------------------------

attractors = np.random.uniform(-1, 1, (N_ATTRACTORS, 3))
attractors = attractors / np.linalg.norm(attractors, axis=1)[:, None]

# amplituder (ψ)
amplitudes = np.ones(N_ATTRACTORS) / N_ATTRACTORS

# Born rule (forventning)
expected_probs = amplitudes**2
expected_probs /= np.sum(expected_probs)

# -----------------------------
# SOFTMAX (kvante-lignende valg)
# -----------------------------

def softmax(x, temp=1.0):
    x = x / temp
    e = np.exp(x - np.max(x))
    return e / np.sum(e)

# -----------------------------
# SIMULATION
# -----------------------------

results = []

for s in range(N_SYSTEMS):

    state = np.random.uniform(-1, 1, 3)

    for t in range(STEPS):

        alignments = np.array([
            np.dot(state, a) for a in attractors
        ])

        # 🔥 IKKE-LINEÆR VEKTING (kritisk)
        weights = softmax(np.abs(alignments)**2, TEMPERATURE)

        # relasjonell "pull"
        pull = np.zeros(3)

        for i in range(N_ATTRACTORS):
            pull += attractors[i] * weights[i]

        if np.linalg.norm(pull) > 0:
            pull = pull / np.linalg.norm(pull)

        # dynamikk
        state = state + SELECTION_STRENGTH * pull

        # støy (må være der!)
        state += np.random.normal(0, NOISE, 3)

    # kollaps (måling)
    distances = np.array([
        np.linalg.norm(state - a) for a in attractors
    ])

    # 🔥 probabilistisk kollaps (ikke hard winner)
    collapse_probs = softmax(-distances, temp=0.5)
    winner = np.random.choice(range(N_ATTRACTORS), p=collapse_probs)

    results.append(winner)

# -----------------------------
# ANALYSE
# -----------------------------

counts = np.bincount(results, minlength=N_ATTRACTORS)
probs = counts / np.sum(counts)

print("\n--- QUANTUM MAPPING TEST V2 ---\n")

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

plt.title("GTRCM vs Quantum Probability (V2)")
plt.xlabel("Attractor")
plt.ylabel("Probability")
plt.legend()

plt.show()