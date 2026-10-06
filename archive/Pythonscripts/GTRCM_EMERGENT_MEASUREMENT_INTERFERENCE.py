# ============================================================
# GTRCM_EMERGENT_MEASUREMENT_INTERFERENCE.py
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

ETA = 0.01
NOISE = 0.01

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
# EVOLUTION (INTERFERENCE)
# -----------------------------
def evolve(state):

    c = project(state)

    # 🔥 INTERFERENS-BASERT RELASJON
    new_c = np.zeros_like(c, dtype=complex)

    for i in range(N_ATTRACTORS):
        for j in range(N_ATTRACTORS):
            if i != j:
                # fase-relasjon mellom komponenter
                phase_rel = c[j] * np.conj(c[i])
                new_c[i] += ETA * phase_rel * c[j]

    c = c + new_c

    # 🔥 STRUKTURERT STØY (amplitude + fase)
    noise = (np.random.randn(N_ATTRACTORS) + 1j*np.random.randn(N_ATTRACTORS)) * NOISE
    c = c + noise

    # normalisering (bevarer total sannsynlighet)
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

    # 🔥 ingen random sampling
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
plt.title("Emergent Measurement (Interference-Based)")
plt.grid(alpha=0.3)
plt.show()