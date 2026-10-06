# ============================================================
# GTRCM_LEPTON_SPECTRUM_COMPLEX_LOCAL_GAUGE.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# 1. REAL DATA (GeV)
# ============================================================

masses_real = np.array([
    0.000511,
    0.105,
    1.777
])

labels = ["e", "mu", "tau"]

# ============================================================
# 2. BUILD STRUCTURED RELATIONAL STATES
# ============================================================

np.random.seed(42)

N = 90
D_dim = 16

num_clusters = 3
cluster_size = N // num_clusters

# cluster centers
centers = np.random.randn(num_clusters, D_dim) + 1j * np.random.randn(num_clusters, D_dim)

for k in range(num_clusters):
    centers[k] /= np.linalg.norm(centers[k])

# states
s = np.zeros((N, D_dim), dtype=complex)

for i in range(N):

    cluster = i // cluster_size
    if cluster >= num_clusters:
        cluster = num_clusters - 1

    noise_scale = [0.05, 0.2, 0.5][cluster]

    noise = noise_scale * (
        np.random.randn(D_dim) + 1j * np.random.randn(D_dim)
    )

    direction = np.zeros(D_dim, dtype=complex)
    direction[cluster] = 1.0

    s[i] = centers[cluster] + noise + 0.8 * direction
    s[i] /= np.linalg.norm(s[i])

# ============================================================
# 3. 🔥 INTERNAL METRIC (GAUGE STRUCTURE)
# ============================================================

# Dette er det nye — bryter symmetri i tilstandsrommet
G = np.diag(np.linspace(1.0, 2.0, D_dim))

# ============================================================
# 4. COMPLEX LOCAL RELATIONAL MATRIX (MED G)
# ============================================================

W = np.zeros((N, N), dtype=complex)

for i in range(N):
    for j in range(N):

        if i == j:
            continue

        # 🔥 HER brukes G
        c = np.vdot(s[i], G @ s[j])

        amp = np.abs(c)
        phase = np.angle(c)

        W[i, j] = (amp**2) * np.exp(1j * phase)

# Hermitisk symmetri
W = 0.5 * (W + W.conj().T)

# ============================================================
# 5. COMPLEX LAPLACIAN
# ============================================================

D = np.diag(np.sum(W, axis=1))
L = D - W

# ============================================================
# 6. EIGENVALUES
# ============================================================

eigvals = np.linalg.eigvals(L)

eigvals = np.real(eigvals)
eigvals = np.sort(eigvals)

eigvals = eigvals[1:50]

print("\nEigenvalue range:")
print("min λ:", eigvals.min())
print("max λ:", eigvals.max())

# ============================================================
# 7. FIT SCALE
# ============================================================

v = 246.0

init_lambdas = eigvals[:3]
y = np.log(masses_real / v)

alpha = - np.sum(init_lambdas * y) / np.sum(init_lambdas**2)

print("\n======================================")
print("Fitted alpha:", alpha)
print("======================================")

# ============================================================
# 8. MATCH MASSES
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
# 9. PRINT RESULTS
# ============================================================

print("\nBEST MATCHES:")
for i, (lam, pred) in enumerate(best_matches):
    print(f"{labels[i]}:")
    print(f"  lambda = {lam:.6f}")
    print(f"  real   = {masses_real[i]:.6e}")
    print(f"  pred   = {pred:.6e}")
    print()

# ============================================================
# 10. PLOT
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
plt.title("Lepton Mass Spectrum (Relational + Gauge Structure)")
plt.legend()
plt.grid()

plt.show()