import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

N = 64
STEPS = 200
DT = 0.05

# Hamiltonian
H = np.zeros((N, N), dtype=complex)
for i in range(N):
    H[i, (i-1) % N] = -1
    H[i, (i+1) % N] = -1
    H[i, i] = 2

U = expm(-1j * H * DT)

# ============================================
# TO PLANBØLGER (REN INTERFERENS)
# ============================================

x = np.arange(N)

k1 = 2 * np.pi * 5 / N
k2 = 2 * np.pi * 10 / N

psi = np.exp(1j * k1 * x) + np.exp(1j * k2 * x)
psi = psi / np.linalg.norm(psi)

results = []

for _ in range(STEPS):
    psi = U @ psi
    results.append(np.abs(psi)**2)

results = np.array(results)

plt.imshow(results.T, aspect='auto')
plt.colorbar(label="Probability")
plt.xlabel("Time")
plt.ylabel("Position")
plt.title("Plane Wave Interference")
plt.show()