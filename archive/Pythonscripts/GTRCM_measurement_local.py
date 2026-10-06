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

# initial state
psi = np.zeros(N, dtype=complex)
psi[20] = 1.0
psi[44] = 1.0
psi = psi / np.linalg.norm(psi)

FILTER_STRENGTH = 0.2  # sterkere

def local_filter(psi):
    prob = np.abs(psi)**2
    new_psi = psi.copy()

    for i in range(N):
        neighbors = [(i-1) % N, i, (i+1) % N]

        local_avg = np.mean(prob[neighbors])

        # ikke-lineær lokal vekst
        growth = (prob[i] - local_avg)

        new_psi[i] *= (1 + FILTER_STRENGTH * growth)

    # normaliser etterpå
    new_psi = new_psi / np.linalg.norm(new_psi)

    return new_psi

results = []

for t in range(STEPS):
    psi = U @ psi

    if t > 50:
        psi = local_filter(psi)

    results.append(np.abs(psi)**2)

results = np.array(results)

plt.imshow(results.T, aspect='auto')
plt.colorbar(label="Probability")
plt.xlabel("Time")
plt.ylabel("Position")
plt.title("Emergent Measurement (Local Selection)")
plt.show()