# ============================================================
# GTRCM_SUPERPOSITION_TEST.py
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

NOISE = 0.01
ETA = 0.05   # relasjoneringsrate

# -----------------------------
# BASIS (attractors = basis)
# -----------------------------
basis = np.random.randn(N_ATTRACTORS, DIM) + 1j*np.random.randn(N_ATTRACTORS, DIM)

# ortonormaliser (VIKTIG!)
for i in range(N_ATTRACTORS):
    for j in range(i):
        proj = np.vdot(basis[j], basis[i]) * basis[j]
        basis[i] -= proj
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
# BUILD STATE FROM AMPLITUDES
# -----------------------------
def build_state(coeffs):
    state = np.zeros(DIM, dtype=complex)
    for i in range(N_ATTRACTORS):
        state += coeffs[i] * basis[i]
    return state

# -----------------------------
# PROJECT BACK TO COEFF SPACE
# -----------------------------
def project_coeffs(state):
    coeffs = np.array([np.vdot(basis[i], state) for i in range(N_ATTRACTORS)])
    return coeffs

# -----------------------------
# RELATIONING (NO SELECTION!)
# -----------------------------
def evolve(state):

    coeffs = project_coeffs(state)

    # relasjonering = blanding av amplituder
    for i in range(N_ATTRACTORS):
        for j in range(N_ATTRACTORS):
            if i != j:
                coupling = np.vdot(basis[i], basis[j])  # ~0 hvis ortonormal
                coeffs[i] += ETA * coupling * coeffs[j]

    # liten støy i fase
    phase_noise = np.exp(1j * np.random.randn(N_ATTRACTORS) * NOISE)
    coeffs *= phase_noise

    # normaliser (unitary-ish)
    coeffs /= np.linalg.norm(coeffs)

    return build_state(coeffs)

# -----------------------------
# ONE RUN
# -----------------------------
def run_sim():

    # start i korrekt superposisjon
    coeffs = amplitudes.copy()
    state = build_state(coeffs)

    for _ in range(STEPS):
        state = evolve(state)

    # mål i basis
    coeffs = project_coeffs(state)
    probs = np.abs(coeffs)**2
    probs /= probs.sum()

    # trekk utfall (måling)
    return np.random.choice(N_ATTRACTORS, p=probs)

# -----------------------------
# RUN MANY TIMES
# -----------------------------
results = np.zeros(N_ATTRACTORS)

for _ in range(RUNS):
    winner = run_sim()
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
plt.title("GTRCM Superposition Test")
plt.grid(alpha=0.3)
plt.show()