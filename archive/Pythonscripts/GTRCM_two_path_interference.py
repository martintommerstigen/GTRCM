import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)

# ============================================
# CONFIG
# ============================================

N = 5000

# faseforskjell
phi_values = np.linspace(0, 2*np.pi, 50)

results = []

for phi in phi_values:

    counts = 0

    for _ in range(N):

        # to "paths"
        psi1 = 1/np.sqrt(2)
        psi2 = 1/np.sqrt(2) * np.exp(1j * phi)

        # total amplitude
        psi = psi1 + psi2

        prob = np.abs(psi)**2

        counts += prob

    results.append(counts / N)

# normaliser
results = np.array(results)
results = results / np.max(results)

# ============================================
# PLOT
# ============================================

plt.plot(phi_values, results)
plt.title("Two-Path Interference Pattern")
plt.xlabel("Phase difference")
plt.ylabel("Relative probability")
plt.show()