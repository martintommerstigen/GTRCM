# ============================================================
# GTRCM_EMERGENT_MEASUREMENT.py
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

ETA = 0.05
GAMMA = 0.2   # 🔥 styrke på selv-forsterkning
NOISE = 0.001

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

# -----------------------------
# BUILD / PROJECT
# -----------------------------
def build_state(c):
    return sum(c[i]*basis[i] for i in range(N_ATTRACTORS))

def project(state):
    return np.array([np.vdot(basis[i], state) for i in range(N_ATTRACTORS)])

# -----------------------------
# EVOLUTION WITH INSTABILITY
# -----------------------------
def evolve(state):

    c = project(state)

    # 🔥 RELASJONERING (svak)
    for i in range(N_ATTRACTORS):
        for j in range(N_ATTRACTORS):
            if i != j:
                c[i] += ETA * c[j] * 0.01

    # 🔥 SELV-FORSTERKNING (KOLLAPS-KANDIDAT)
    c = c + GAMMA * (np.abs(c)**2 * c)

    # 🔥 LITT STØY (bryter symmetri)
    c *= np.exp(1j * np.random.randn(N_ATTRACTORS) * NOISE)

    # normaliser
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

    return np.argmax(probs)  # ingen random!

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
print("\nExpected:")
for i,p in enumerate(expected_probs):
    print(f"A{i}: {p:.3f}")

print("\nObserved:")
for i,p in enumerate(observed):
    print(f"A{i}: {p:.3f}")

# -----------------------------
# PLOT
# -----------------------------
x = np.arange(N_ATTRACTORS)

plt.figure(figsize=(8,5))
plt.bar(x-0.2, expected_probs, width=0.4, label="Expected")
plt.bar(x+0.2, observed, width=0.4, label="Observed")
plt.legend()
plt.title("Emergent Measurement (No Sampling)")
plt.grid(alpha=0.3)
plt.show()