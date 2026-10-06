import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

N = 64
STEPS = 200
DT = 0.05

# ============================================
# Hamiltonian (lokal kobling)
# ============================================

H = np.zeros((N, N), dtype=complex)

for i in range(N):
    H[i, (i-1) % N] = -1
    H[i, (i+1) % N] = -1
    H[i, i] = 2

# unitary operator
U = expm(-1j * H * DT)

# ============================================
# initial state
# ============================================

psi = np.zeros(N, dtype=complex)
psi[20] = 1.0
psi[44] = 1.0
psi = psi / np.linalg.norm(psi)

# ============================================
# evolve
# ============================================

results = []

for _ in range(STEPS):
    psi = U @ psi
    results.append(np.abs(psi)**2)

results = np.array(results)

plt.imshow(results.T, aspect='auto')
plt.colorbar(label="Probability")
plt.xlabel("Time")
plt.ylabel("Position")
plt.title("Unitary Double Source Interference")
plt.show()