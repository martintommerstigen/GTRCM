import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

N = 64
STEPS = 200
DT = 0.05

# ============================================
# Hamiltonian (som før)
# ============================================

H = np.zeros((N, N), dtype=complex)

for i in range(N):
    H[i, (i-1) % N] = -1
    H[i, (i+1) % N] = -1
    H[i, i] = 2

U = expm(-1j * H * DT)

# ============================================
# initial state (superposisjon)
# ============================================

psi = np.zeros(N, dtype=complex)
psi[20] = 1.0
psi[44] = 1.0
psi = psi / np.linalg.norm(psi)

# ============================================
# filtrering (måling)
# ============================================

FILTER_STRENGTH = 0.02  # liten!

def apply_filter(psi):
    prob = np.abs(psi)**2

    # forsterk sterke, svekk svake
    modifier = 1 + FILTER_STRENGTH * (prob - np.mean(prob))

    psi_new = psi * modifier

    # viktig: normaliser etter filtrering
    psi_new = psi_new / np.linalg.norm(psi_new)

    return psi_new

# ============================================
# evolve
# ============================================

results = []

for t in range(STEPS):
    psi = U @ psi

    # aktiver "måling" etter litt tid
    if t > 50:
        psi = apply_filter(psi)

    results.append(np.abs(psi)**2)

results = np.array(results)

plt.imshow(results.T, aspect='auto')
plt.colorbar(label="Probability")
plt.xlabel("Time")
plt.ylabel("Position")
plt.title("Emergent Measurement (Filtering)")
plt.show()