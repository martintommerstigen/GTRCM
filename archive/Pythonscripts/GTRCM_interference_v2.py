import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================
# CONFIG
# ============================================

N_SYSTEMS = 3000
STEPS = 120

DT = 0.05
OMEGA = 2.0        # fasehastighet
COUPLING = 0.08    # relasjonering mellom attractorer

# ============================================
# INITIAL STATE (KOMPLEKS!)
# ============================================

def random_state(n=2):
    real = np.random.uniform(-1, 1, n)
    imag = np.random.uniform(-1, 1, n)
    psi = real + 1j * imag
    return psi / np.linalg.norm(psi)

# ============================================
# RELATIONAL DYNAMICS (MED FASE)
# ============================================

def evolve(psi):

    # fase-rotasjon (Schrödinger-lignende)
    phase = np.exp(1j * OMEGA * DT)
    psi = psi * phase

    # kobling mellom attractorer (interferensgrunnlag)
    interaction = np.zeros_like(psi, dtype=complex)

    for i in range(len(psi)):
        for j in range(len(psi)):
            if i == j:
                continue

            # forskjell i amplitude + fase
            interaction[i] += (psi[j] - psi[i])

    psi = psi + COUPLING * interaction

    # NORMALISERING (kritisk for QM!)
    norm = np.linalg.norm(psi)
    if norm > 0:
        psi = psi / norm

    return psi

# ============================================
# MEASUREMENT (Born rule)
# ============================================

def measure(psi):
    probs = np.abs(psi)**2
    probs = probs / np.sum(probs)
    return np.random.choice(len(psi), p=probs)

# ============================================
# EXPERIMENT: INTERFERENCE
# ============================================

results = np.zeros(2)

for s in range(N_SYSTEMS):

    psi = random_state(2)

    for t in range(STEPS):
        psi = evolve(psi)

    outcome = measure(psi)
    results[outcome] += 1

results /= np.sum(results)

print("\n--- GTRCM INTERFERENCE V2 ---\n")
print(f"A: {results[0]:.4f}")
print(f"B: {results[1]:.4f}")

# ============================================
# PLOT
# ============================================

plt.bar(["A","B"], results)
plt.title("Interference Test (Complex Relational Dynamics)")
plt.ylabel("Probability")
plt.show()