import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================
# CONFIG
# ============================================

N_SYSTEMS = 4000
FIELD_DIM = 16
STEPS = 80

phi_values = np.linspace(0, 2*np.pi, 80)
results = []

# ============================================
# INIT FIELD
# ============================================

def init_field():
    # høy-dimensjonalt relasjonelt felt
    f = np.random.normal(0, 1, FIELD_DIM) + 1j*np.random.normal(0, 1, FIELD_DIM)
    return f

# ============================================
# RELATIONAL EVOLUTION (ikke QM)
# ============================================

def evolve_field(f):

    new_f = f.copy()

    for i in range(len(f)):
        interaction = 0j

        for j in range(len(f)):
            if i == j:
                continue

            # svak relasjonell kobling
            interaction += (f[j] - f[i])

        new_f[i] += 0.01 * interaction

    return new_f

# ============================================
# 🔥 FILTRERING (DETTE ER HELE POENGET)
# ============================================

def project_to_observable(f, phi):

    # to "målekanaler"
    basis_A = np.zeros_like(f, dtype=complex)
    basis_B = np.zeros_like(f, dtype=complex)

    basis_A[0] = 1.0
    basis_B[1] = np.exp(1j * phi)

    # projeksjon
    amp_A = np.vdot(basis_A, f)
    amp_B = np.vdot(basis_B, f)

    # 🔥 HER oppstår interferens
    psi = np.array([amp_A, amp_B])

    # normaliser
    norm = np.linalg.norm(psi)
    if norm > 0:
        psi /= norm

    return psi

# ============================================
# MEASURE
# ============================================

def measure(psi):
    probs = np.abs(psi)**2
    return probs / np.sum(probs)

# ============================================
# EXPERIMENT
# ============================================

for phi in phi_values:

    total = 0.0

    for _ in range(N_SYSTEMS):

        f = init_field()

        for _ in range(STEPS):
            f = evolve_field(f)

        psi = project_to_observable(f, phi)

        total += measure(psi)[0]

    results.append(total / N_SYSTEMS)

results = np.array(results)

# normaliser for plotting
results = (results - results.min()) / (results.max() - results.min())

# ============================================
# PLOT
# ============================================

plt.plot(phi_values, results)
plt.title("Emergent Interference from Filtering (GTRCM)")
plt.xlabel("Phase difference")
plt.ylabel("Relative probability (A)")
plt.grid(True)
plt.show()

# ============================================
# PRINT
# ============================================

print("\n--- FILTER PROJECTION TEST ---\n")
print(f"Min: {results.min():.4f}")
print(f"Max: {results.max():.4f}")
print(f"Range: {(results.max() - results.min()):.4f}")