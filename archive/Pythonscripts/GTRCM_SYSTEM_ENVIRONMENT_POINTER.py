# ============================================================
# GTRCM_SYSTEM_ENVIRONMENT_POINTER.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
N_SYS = 3
N_ENV = 16

DIM = N_SYS * N_ENV

STEPS = 200
RUNS = 600

ETA = 0.02
COUPLING = 0.05
NOISE = 0.001

# -----------------------------
# INDEX
# -----------------------------
def idx(s, e):
    return s * N_ENV + e

# -----------------------------
# INITIAL STATE
# -----------------------------
def initialize_state():
    sys = np.random.randn(N_SYS) + 1j*np.random.randn(N_SYS)
    sys /= np.linalg.norm(sys)

    env = np.ones(N_ENV, dtype=complex)
    env /= np.linalg.norm(env)

    psi = np.zeros(DIM, dtype=complex)

    for s in range(N_SYS):
        for e in range(N_ENV):
            psi[idx(s, e)] = sys[s] * env[e]

    psi /= np.linalg.norm(psi)
    return psi

# -----------------------------
# EVOLUTION
# -----------------------------
def evolve(psi):
    new = np.copy(psi)

    # -----------------------------
    # RELASJONERING (unitær kjerne)
    # -----------------------------
    for i in range(DIM):
        for j in range(DIM):
            if i != j:
                phase = psi[j] * np.conj(psi[i])
                antisym = phase - np.conj(phase)

                new[i] += ETA * antisym * psi[j]

    # -----------------------------
    # 🔥 POINTER BASIS KOBLING
    # miljø "leser" systemtilstand
    # -----------------------------
    for s in range(N_SYS):
        for e in range(N_ENV):
            i = idx(s, e)

            # hver system-state får unik miljøsignatur
            phase_kick = np.exp(1j * 0.15 * s * e)

            new[i] += COUPLING * phase_kick * psi[i]

    # -----------------------------
    # STØY (trigger decoherence)
    # -----------------------------
    noise = NOISE * (np.random.randn(DIM) + 1j*np.random.randn(DIM))
    new += noise

    # normalisering
    new /= np.linalg.norm(new)

    return new

# -----------------------------
# REDUCED DENSITY MATRIX
# -----------------------------
def reduced_density(psi):
    rho = np.zeros((N_SYS, N_SYS), dtype=complex)

    for s1 in range(N_SYS):
        for s2 in range(N_SYS):
            val = 0.0
            for e in range(N_ENV):
                val += psi[idx(s1, e)] * np.conj(psi[idx(s2, e)])
            rho[s1, s2] = val

    return rho

# -----------------------------
# SINGLE RUN
# -----------------------------
def run_single():
    psi = initialize_state()

    for _ in range(STEPS):
        psi = evolve(psi)

    rho = reduced_density(psi)

    probs = np.real(np.diag(rho))
    winner = np.argmax(probs)

    return winner

# -----------------------------
# ENSEMBLE
# -----------------------------
def run_experiment():
    results = np.zeros(N_SYS)

    for _ in range(RUNS):
        winner = run_single()
        results[winner] += 1

    return results / RUNS

# -----------------------------
# EXPECTED
# -----------------------------
def expected_distribution():
    samples = 5000
    acc = np.zeros(N_SYS)

    for _ in range(samples):
        sys = np.random.randn(N_SYS) + 1j*np.random.randn(N_SYS)
        sys /= np.linalg.norm(sys)
        acc += np.abs(sys)**2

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
labels = [f"A{i}" for i in range(N_SYS)]
x = np.arange(N_SYS)

plt.figure(figsize=(8,5))
plt.bar(x - 0.15, expected, width=0.3, label="Expected (|A|^2)")
plt.bar(x + 0.15, observed, width=0.3, label="Observed")

plt.xticks(x, labels)
plt.ylabel("Probability")
plt.title("GTRCM System + Environment (Pointer Basis)")
plt.legend()

plt.tight_layout()
plt.show()