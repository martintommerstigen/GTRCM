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
# INIT FIELD (🔴 ENDRET: KOHERENT FELT)
# ============================================

def init_field():

    f = np.zeros(FIELD_DIM, dtype=complex)

    # velg en "bølgetilstand"
    k = np.random.randint(1, 4)

    for i in range(FIELD_DIM):
        phase = 2 * np.pi * k * i / FIELD_DIM
        f[i] = np.exp(1j * phase)

    return f


# ============================================
# RELATIONAL EVOLUTION (SAMME SOM FØR)
# ============================================

def evolve_field(f):

    new_f = f.copy()

    for i in range(len(f)):
        interaction = 0j

        for j in range(len(f)):
            if i == j:
                continue

            interaction += (f[j] - f[i])

        new_f[i] += 0.01 * interaction

    return new_f


# ============================================
# FILTRERING / PROJEKSJON (SAMME)
# ============================================

def project_to_observable(f, phi):

    basis_A = np.zeros_like(f, dtype=complex)
    basis_B = np.zeros_like(f, dtype=complex)

    basis_A[0] = 1.0
    basis_B[1] = np.exp(1j * phi)

    amp_A = np.vdot(basis_A, f)
    amp_B = np.vdot(basis_B, f)

    psi = np.array([amp_A, amp_B])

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
plt.title("Emergent Interference from Filtering (Coherent Field)")
plt.xlabel("Phase difference")
plt.ylabel("Relative probability (A)")
plt.grid(True)
plt.show()


# ============================================
# PRINT
# ============================================

print("\n--- FILTER PROJECTION TEST (COHERENT FIELD) ---\n")
print(f"Min: {results.min():.4f}")
print(f"Max: {results.max():.4f}")
print(f"Range: {(results.max() - results.min()):.4f}")