# ============================================================
# GTRCM_EMERGENT_MEASUREMENT_INTERFERENCE_STRUCTURED.py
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

ETA = 0.015
NOISE = 0.002

ASYM = 0.05   # 🔥 ekstremt svak strukturell asymmetri

# -----------------------------
# INITIAL STATE
# -----------------------------
def initialize_state():
    real = np.random.randn(N_ATTRACTORS)
    imag = np.random.randn(N_ATTRACTORS)
    c = real + 1j * imag
    c /= np.linalg.norm(c)
    return c

# -----------------------------
# STRUCTURED UNITARY DYNAMICS
# -----------------------------
def evolve(c):
    new_c = np.copy(c)

    for i in range(N_ATTRACTORS):
        for j in range(N_ATTRACTORS):
            if i != j:
                phase = c[j] * np.conj(c[i])

                # 🔥 anti-symmetrisk kjerne (unitær del)
                antisym = phase - np.conj(phase)

                # 🔥 svak amplitudebasert struktur (IKKE bias, kun relasjonell effekt)
                weight = np.abs(c[j])**2 - np.abs(c[i])**2

                interaction = antisym * (1 + ASYM * weight)

                new_c[i] += ETA * interaction * c[j]

    # 🔥 liten støy for å trigge instabilitet (måling)
    noise = NOISE * (np.random.randn(N_ATTRACTORS) + 1j*np.random.randn(N_ATTRACTORS))
    new_c += noise

    # normalisering
    new_c /= np.linalg.norm(new_c)

    return new_c

# -----------------------------
# SINGLE RUN
# -----------------------------
def run_single():
    c = initialize_state()

    for _ in range(STEPS):
        c = evolve(c)

    probs = np.abs(c)**2
    return probs

# -----------------------------
# MANY RUNS
# -----------------------------
def run_experiment():
    results = np.zeros(N_ATTRACTORS)

    for _ in range(RUNS):
        probs = run_single()
        winner = np.argmax(probs)
        results[winner] += 1

    return results / RUNS

# -----------------------------
# EXPECTED (Born)
# -----------------------------
def expected_distribution():
    c0 = initialize_state()
    return np.abs(c0)**2

# -----------------------------
# MAIN
# -----------------------------
expected = expected_distribution()
observed = run_experiment()

print("\nExpected (|A|^2):")
for i, val in enumerate(expected):
    print(f"A{i}: {val:.3f}")

print("\nObserved:")
for i, val in enumerate(observed):
    print(f"A{i}: {val:.3f}")

# -----------------------------
# PLOT
# -----------------------------
labels = [f"A{i}" for i in range(N_ATTRACTORS)]
x = np.arange(N_ATTRACTORS)

plt.figure(figsize=(8,5))
plt.bar(x - 0.15, expected, width=0.3, label="Expected |A|^2")
plt.bar(x + 0.15, observed, width=0.3, label="Observed")

plt.xticks(x, labels)
plt.ylabel("Probability")
plt.title("GTRCM Emergent Measurement (Structured Unitary Interference)")
plt.legend()

plt.tight_layout()
plt.show()