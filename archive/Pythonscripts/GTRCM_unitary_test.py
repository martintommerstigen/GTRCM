import numpy as np
import matplotlib.pyplot as plt
import scipy.linalg

np.random.seed(10)

# ============================================
# CONFIG
# ============================================

N_SYSTEMS = 4000
STEPS = 120

DT = 0.05

# faseforskjell (som dobbelspalte)
phi_values = np.linspace(0, 2*np.pi, 80)

results = []

# ============================================
# UNITARY OPERATOR (2x2 "Hamiltonian")
# ============================================

def unitary_step(psi):

    # Hermitisk "Hamiltonian"
    H = np.array([
        [1.0, 0.5],
        [0.5, 1.0]
    ], dtype=complex)

    # unitary evolusjon: exp(-iHdt)
    U = scipy.linalg.expm(-1j * H * DT)

    psi = U @ psi

    # normalisering (burde være unødvendig, men sikkerhet)
    psi = psi / np.linalg.norm(psi)

    return psi

# ============================================
# INITIAL STATE
# ============================================

def init_state():
    psi = np.array([1.0 + 0j, 1.0 + 0j]) / np.sqrt(2)
    return psi

# ============================================
# MEASUREMENT
# ============================================

def measure(psi):
    probs = np.abs(psi)**2
    probs /= np.sum(probs)
    return probs

# ============================================
# EXPERIMENT
# ============================================

for phi in phi_values:

    total = 0.0

    for _ in range(N_SYSTEMS):

        psi = init_state()

        # injiser faseforskjell
        psi[1] *= np.exp(1j * phi)

        # evolusjon
        for _ in range(STEPS):
            psi = unitary_step(psi)

        probs = measure(psi)
        total += probs[0]

    results.append(total / N_SYSTEMS)

results = np.array(results)

# normaliser for plotting
results = (results - results.min()) / (results.max() - results.min())

# ============================================
# PLOT
# ============================================

plt.plot(phi_values, results)
plt.title("Unitary Evolution Test (GTRCM vs QM)")
plt.xlabel("Phase difference")
plt.ylabel("Relative probability (A)")
plt.grid(True)
plt.show()

# ============================================
# PRINT
# ============================================

print("\n--- UNITARY TEST ---\n")
print(f"Min: {results.min():.4f}")
print(f"Max: {results.max():.4f}")
print(f"Range: {(results.max() - results.min()):.4f}")