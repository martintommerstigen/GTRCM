# ============================================================
# GTRCM_EMERGENT_MEASUREMENT_RELATIONAL.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_ATTRACTORS = 3
STEPS = 300
RUNS = 800

ETA = 0.015
NOISE = 0.002

INSTABILITY = 0.01   # 🔥 ekstremt svak – kritisk parameter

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
# RELATIONAL DYNAMICS + INSTABILITY
# -----------------------------
def evolve(c):
    new_c = np.copy(c)

    for i in range(N_ATTRACTORS):
        for j in range(N_ATTRACTORS):
            if i != j:
                phase = c[j] * np.conj(c[i])
                antisym = phase - np.conj(phase)

                new_c[i] += ETA * antisym * c[j]

    # -----------------------------
    # 🔥 RELASJONELL INSTABILITET
    # -----------------------------
    probs = np.abs(new_c)**2

    # lokal kontrast = relasjonell "spenning"
    contrast = probs - np.mean(probs)

    # forsterk små forskjeller (ikke kollaps!)
    new_c += INSTABILITY * contrast * new_c

    # -----------------------------
    # STØY (trigger)
    # -----------------------------
    noise = NOISE * (np.random.randn(N_ATTRACTORS) + 1j*np.random.randn(N_ATTRACTORS))
    new_c += noise

    # normalisering
    new_c /= np.linalg.norm(new_c)

    return new_c

# -----------------------------
# SINGLE RUN
# -----------------------------
def run_single(c0):
    c = np.copy(c0)

    for _ in range(STEPS):
        c = evolve(c)

    probs = np.abs(c)**2
    winner = np.argmax(probs)
    return winner

# -----------------------------
# ENSEMBLE EXPERIMENT
# -----------------------------
def run_experiment():
    results = np.zeros(N_ATTRACTORS)

    for _ in range(RUNS):
        c0 = initialize_state()
        winner = run_single(c0)
        results[winner] += 1

    return results / RUNS

# -----------------------------
# EXPECTED (ENSEMBLE)
# -----------------------------
def expected_distribution():
    samples = 5000
    acc = np.zeros(N_ATTRACTORS)

    for _ in range(samples):
        c0 = initialize_state()
        acc += np.abs(c0)**2

    return acc / samples

# -----------------------------
# MAIN
# -----------------------------
expected = expected_distribution()
observed = run_experiment()

print("\nExpected (ensemble |A|^2):")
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
plt.bar(x - 0.15, expected, width=0.3, label="Expected (ensemble |A|^2)")
plt.bar(x + 0.15, observed, width=0.3, label="Observed")

plt.xticks(x, labels)
plt.ylabel("Probability")
plt.title("GTRCM Emergent Measurement (Relational Instability)")
plt.legend()

plt.tight_layout()
plt.show()