# ============================================================
# GTRCM_LEPTON_SPECTRUM_SCAN_FIXED.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# 1. REAL DATA (GeV)
# ============================================================

masses_real = np.array([
    0.000511,   # electron
    0.105,      # muon
    1.777       # tau
])

labels = ["e", "mu", "tau"]

# ============================================================
# 2. BUILD RELATIONAL MATRIX (W)
# ============================================================

np.random.seed(42)
N = 80

coords = np.random.rand(N, 3)

W = np.zeros((N, N), dtype=np.complex128)

for i in range(N):
    for j in range(N):
        dist = np.linalg.norm(coords[i] - coords[j])

        # amplitude (GEOMETRI)
        amp = np.exp(-dist * 5.0)

        # fase (DYNAMIKK)
        phase = np.exp(1j * dist * 10.0)

        W[i, j] = amp * phase

# Hermitisk
W = (W + W.conj().T) / 2

# ============================================================
# 3. SPLITT: GEOMETRI vs DYNAMIKK (KRITISK)
# ============================================================

W_real = np.real(W)      # brukes til masse / spektrum
W_imag = np.imag(W)      # brukes til dynamikk (ikke brukt her)

# ============================================================
# 4. LAPLACIAN (REN GEOMETRI)
# ============================================================

D = np.diag(W_real.sum(axis=1))
L = D - W_real

# ============================================================
# 5. EIGENVALUES (SKAL VÆRE >= 0)
# ============================================================

eigvals = np.linalg.eigvalsh(L)
eigvals = np.sort(eigvals)

# fjern nullmodus
eigvals = eigvals[1:40]

print("\nEigenvalue range:")
print("min λ:", eigvals.min())
print("max λ:", eigvals.max())

# ============================================================
# 6. FIT ALPHA (LOG-LINEÆR)
# ============================================================

v = 246.0

# bruk tre første for grov fit
init_lambdas = eigvals[:3]

y = np.log(masses_real / v)

alpha = - np.sum(init_lambdas * y) / np.sum(init_lambdas**2)

print("\n======================================")
print("Fitted alpha:", alpha)
print("======================================")

# ============================================================
# 7. SCAN BEST MATCHES
# ============================================================

best_matches = []

for i, m_real in enumerate(masses_real):

    best_lambda = None
    best_pred = None
    best_err = 1e9

    for lam in eigvals:

        m_pred = v * np.exp(-alpha * lam)

        err = abs(np.log(m_pred) - np.log(m_real))

        if err < best_err:
            best_err = err
            best_lambda = lam
            best_pred = m_pred

    best_matches.append((best_lambda, best_pred))

# ============================================================
# 8. PRINT RESULTS
# ============================================================

print("\nBEST MATCHES:")
for i, (lam, pred) in enumerate(best_matches):
    print(f"{labels[i]}:")
    print(f"  lambda = {lam:.6f}")
    print(f"  real   = {masses_real[i]:.6e}")
    print(f"  pred   = {pred:.6e}")
    print()

# ============================================================
# 9. PREPARE PLOT
# ============================================================

lams_plot = []
log_real = []
log_pred = []

for i in range(3):
    lam, pred = best_matches[i]

    lams_plot.append(lam)
    log_real.append(np.log(masses_real[i]))
    log_pred.append(np.log(pred))

lams_plot = np.array(lams_plot)

# ============================================================
# 10. PLOT
# ============================================================

plt.figure()

plt.scatter(lams_plot, log_real, label="Real log(m)")
plt.scatter(lams_plot, log_pred, label="Predicted log(m)")

# fit line
x_line = np.linspace(min(lams_plot), max(lams_plot), 100)
y_line = np.log(v) - alpha * x_line

plt.plot(x_line, y_line, linestyle='--', label="Fit")

plt.xlabel("Eigenvalue λ")
plt.ylabel("log(mass)")
plt.title("Lepton Masses from Relational Spectrum (Fixed Geometry)")
plt.legend()
plt.grid()

plt.show()