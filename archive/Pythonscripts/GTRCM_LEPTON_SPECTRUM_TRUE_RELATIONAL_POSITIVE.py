# ============================================================
# GTRCM_LEPTON_SPECTRUM_TRUE_RELATIONAL_POSITIVE.py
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
# 2. BUILD RELATIONAL STATES (NO SPACE)
# ============================================================

np.random.seed(42)

N = 80       # number of nodes
D_dim = 16   # internal Hilbert dimension

# random complex states
s = np.random.randn(N, D_dim) + 1j * np.random.randn(N, D_dim)

# normalize states
for i in range(N):
    s[i] /= np.linalg.norm(s[i])

# ============================================================
# 3. RELATIONAL MATRIX (PHYSICAL COUPLING)
# ============================================================

W = np.zeros((N, N))

for i in range(N):
    for j in range(N):
        c = np.vdot(s[i], s[j])
        W[i, j] = np.abs(c)**2

# enforce symmetry
W = 0.5 * (W + W.T)

# ============================================================
# 4. LAPLACIAN (GEOMETRY)
# ============================================================

D = np.diag(W.sum(axis=1))
L = D - W

# ============================================================
# 5. EIGENVALUES
# ============================================================

eigvals = np.linalg.eigvalsh(L)
eigvals = np.sort(eigvals)

# remove trivial zero mode
eigvals = eigvals[1:40]

print("\nEigenvalue range:")
print("min λ:", eigvals.min())
print("max λ:", eigvals.max())

# ============================================================
# 6. FIT SCALE (ALPHA)
# ============================================================

v = 246.0

init_lambdas = eigvals[:3]

y = np.log(masses_real / v)

alpha = - np.sum(init_lambdas * y) / np.sum(init_lambdas**2)

print("\n======================================")
print("Fitted alpha:", alpha)
print("======================================")

# ============================================================
# 7. MATCH MASSES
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
# 9. PLOT
# ============================================================

lams_plot = []
log_real = []
log_pred = []

for i in range(3):
    lam, pred = best_matches[i]
    lams_plot.append(lam)
    log_real.append(np.log(masses_real[i]))
    log_pred.append(np.log(pred))

plt.figure()

plt.scatter(lams_plot, log_real, label="Real log(m)")
plt.scatter(lams_plot, log_pred, label="Predicted log(m)")

x_line = np.linspace(min(lams_plot), max(lams_plot), 100)
y_line = np.log(v) - alpha * x_line

plt.plot(x_line, y_line, linestyle="--", label="Fit")

plt.xlabel("Eigenvalue λ")
plt.ylabel("log(mass)")
plt.title("Lepton Mass Spectrum from Relational Geometry (Positive Kernel)")
plt.legend()
plt.grid()

plt.show()