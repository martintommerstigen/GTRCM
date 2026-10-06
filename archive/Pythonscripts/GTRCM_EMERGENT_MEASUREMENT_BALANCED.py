# ============================================================
# GTRCM_EMERGENT_MEASUREMENT_BALANCED.py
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

ETA = 0.02
GAMMA = 0.0000000000   # 🔥 svakt – kritisk område
NOISE = 0.002

# -----------------------------
# BASIS (ortonormal)
# -----------------------------
basis = np.random.randn(N_ATTRACTORS, DIM) + 1j*np.random.randn(N_ATTRACTORS, DIM)

for i in range(N_ATTRACTORS):
    for j in range(i):
        basis[i] -= np.vdot(basis[j], basis[i]) * basis[j]
    basis[i] /= np.linalg.norm(basis[i])

# -----------------------------
# INITIAL AMPLITUDES
# -----------------------------
amplitudes = np.array([0.6, 0.5, 0.7], dtype=complex)
amplitudes /= np.linalg.norm(amplitudes)

expected_probs = np.abs(amplitudes)**2

print("\nExpected (|A|^2):")
for i, p in enumerate(expected_probs):
    print(f"A{i}: {p:.3f}")

# -----------------------------
# BUILD / PROJECT
# -----------------------------
def build_state(c):
    return sum(c[i] * basis[i] for i in range(N_ATTRACTORS))

def project(state):
    return np.array([np.vdot(basis[i], state) for i in range(N_ATTRACTORS)])

# -----------------------------
# EVOLUTION (BALANCED INSTABILITY)
# -----------------------------
def evolve(state):

    c = project(state)

    # 🔹 svak relasjonering (bevarer struktur)
    for i in range(N_ATTRACTORS):
        for j in range(N_ATTRACTORS):
            if i != j:
                c[i] += ETA * c[j] * 0.01

    # 🔥 KRITISK: balansert selv-forsterkning
    power = np.abs(c)**2
    avg_power = np.mean(power)

    # kun avvik fra gjennomsnitt forsterkes/svekkes
    c = c + GAMMA * ((power - avg_power) * c)

    # 🔹 liten fase-støy (symmetribrudd)
    c *= np.exp(1j * np.random.randn(N_ATTRACTORS) * NOISE)

    # normaliser (bevarer total sannsynlighet)
    c /= np.linalg.norm(c)

    return build_state(c)

# -----------------------------
# ONE RUN
# -----------------------------
def run():

    state = build_state(amplitudes.copy())

    for _ in range(STEPS):
        state = evolve(state)

    c = project(state)
    probs = np.abs(c)**2

    # 🔥 INGEN RANDOM — ren emergent vinner
    return np.argmax(probs)

# -----------------------------
# RUN MANY
# -----------------------------
results = np.zeros(N_ATTRACTORS)

for _ in range(RUNS):
    winner = run()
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
plt.title("Emergent Measurement (Balanced Instability)")
plt.grid(alpha=0.3)
plt.show()