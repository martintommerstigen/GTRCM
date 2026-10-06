# ============================================================
# GTRCM_LEPTON_FIT.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# DATA: ekte masser (GeV)
# -----------------------------
masses_real = np.array([
    0.000511,   # electron
    0.105,      # muon
    1.777       # tau
])

labels = ["e", "mu", "tau"]

# -----------------------------
# RELATIONAL SPECTRUM (fra tidligere)
# -----------------------------
np.random.seed(42)
N = 50

coords = np.random.rand(N, 3)

W = np.zeros((N, N))
for i in range(N):
    for j in range(N):
        dist = np.linalg.norm(coords[i] - coords[j])
        W[i, j] = np.exp(-dist * 5)

W = (W + W.T) / 2

D = np.diag(W.sum(axis=1))
L = D - W

eigvals = np.linalg.eigvalsh(L)
eigvals = np.sort(eigvals)

# ta tre første ikke-trivielle modi
lambdas = eigvals[1:4]

# -----------------------------
# FIT: finn alpha
# -----------------------------
v = 246.0  # Higgs scale

# lineær fit i log-rom:
# log(m/v) = -alpha * lambda

y = np.log(masses_real / v)

alpha = - np.sum(lambdas * y) / np.sum(lambdas**2)

print("\nFitted alpha:", alpha)

# -----------------------------
# PREDIKERT MASSE
# -----------------------------
m_pred = v * np.exp(-alpha * lambdas)

# -----------------------------
# PRINT
# -----------------------------
print("\nComparison:")
for i in range(3):
    print(f"{labels[i]}: real={masses_real[i]:.6f}  pred={m_pred[i]:.6f}")

# -----------------------------
# PLOT (VIKTIG!)
# -----------------------------
plt.figure()

plt.scatter(lambdas, np.log(masses_real), label="Real log(m)")
plt.scatter(lambdas, np.log(m_pred), label="Predicted log(m)")

# line
x_line = np.linspace(min(lambdas), max(lambdas), 100)
y_line = np.log(v) - alpha * x_line

plt.plot(x_line, y_line, linestyle='--', label="Fit line")

plt.xlabel("Eigenvalue λ")
plt.ylabel("log(mass)")
plt.title("Lepton Mass Fit from Relational Spectrum")
plt.legend()
plt.grid()

plt.show()