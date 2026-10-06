# ============================================================
# GTRCM_LEPTON_SPECTRUM_NONABELIAN_FINAL.py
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
# 2. GLOBAL PARAMETERS
# ============================================================

np.random.seed(42)

N = 90
D_dim = 16

num_clusters = 3
cluster_size = N // num_clusters

# ============================================================
# 3. NON-ABELIAN GAUGE STRUCTURE
# ============================================================

def random_hermitian(n):
    M = np.random.randn(n, n) + 1j * np.random.randn(n, n)
    return 0.5 * (M + M.conj().T)

G_cluster = [
    random_hermitian(D_dim),
    random_hermitian(D_dim),
    random_hermitian(D_dim)
]

# ============================================================
# 4. BUILD STATES (HIERARCHICAL)
# ============================================================

centers = np.random.randn(num_clusters, D_dim) + 1j * np.random.randn(num_clusters, D_dim)

for k in range(num_clusters):
    centers[k] /= np.linalg.norm(centers[k])

s = np.zeros((N, D_dim), dtype=complex)
cluster_id = np.zeros(N, dtype=int)

for i in range(N):

    cluster = i // cluster_size
    if cluster >= num_clusters:
        cluster = num_clusters - 1

    cluster_id[i] = cluster

    noise_scale = [0.02, 0.1, 0.4][cluster]

    noise = noise_scale * (
        np.random.randn(D_dim) + 1j * np.random.randn(D_dim)
    )

    direction = np.zeros(D_dim, dtype=complex)
    direction[cluster] = 1.0

    s[i] = centers[cluster] + noise + 0.6 * direction
    s[i] /= np.linalg.norm(s[i])

# ============================================================
# 5. NON-ABELIAN RELATIONAL KERNEL
# ============================================================

W = np.zeros((N, N), dtype=complex)

sigma = 0.15

for i in range(N):
    for j in range(N):

        if i == j:
            continue

        ci = cluster_id[i]
        cj = cluster_id[j]

        # Effektiv gauge
        G_eff = 0.5 * (G_cluster[ci] + G_cluster[cj])

        # Multi-channel (justert)
        c1 = np.vdot(s[i], G_eff @ s[j])
        c2 = np.vdot(s[i], (G_eff @ G_eff) @ s[j])
        c = c1 + 0.25 * c2   # 🔥 redusert blanding

        amp = np.abs(c)
        phase = np.angle(c)

        # Lokalitet (forsterket hierarki)
        dist = np.linalg.norm(s[i] - s[j])
        scale = [0.2, 1.0, 2.5][ci]
        local = np.exp(-dist**2 / (sigma * scale))

        # Asymmetri (kontrollert)
        asym = 1 + 0.3 * (ci != cj)

        W[i, j] = asym * local * (amp**2) * np.exp(1j * phase)

# Hermitisk symmetri
W = 0.5 * (W + W.conj().T)

# ============================================================
# 6. NORMALIZED LAPLACIAN
# ============================================================

deg = np.sum(np.real(W), axis=1)
deg = np.abs(deg) + 1e-8

D_inv_sqrt = np.diag(1.0 / np.sqrt(deg))
W_real = np.real(W)

L = np.eye(N) - D_inv_sqrt @ W_real @ D_inv_sqrt

# 🔥 Spektral scaling
L = 5.0 * L

# ============================================================
# 7. EIGENVALUES
# ============================================================

eigvals = np.linalg.eigvalsh(L)
eigvals = np.sort(eigvals)

eigvals = eigvals[1:60]

# 🔥 Ikke-lineær spektral shaping
eigvals = eigvals**1.15

print("\nEigenvalue range:")
print("min λ:", eigvals.min())
print("max λ:", eigvals.max())

# ============================================================
# 8. FIT SCALE
# ============================================================

v = 246.0

init_lambdas = eigvals[:3]
y = np.log(masses_real / v)

alpha = - np.sum(init_lambdas * y) / np.sum(init_lambdas**2)

print("\n======================================")
print("Fitted alpha:", alpha)
print("======================================")

# ============================================================
# 9. MATCH MASSES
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
# 10. PRINT
# ============================================================

print("\nBEST MATCHES:")
for i, (lam, pred) in enumerate(best_matches):
    print(f"{labels[i]}:")
    print(f"  lambda = {lam:.6f}")
    print(f"  real   = {masses_real[i]:.6e}")
    print(f"  pred   = {pred:.6e}")
    print()

# ============================================================
# 11. PLOT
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
plt.title("Lepton Mass Spectrum (Non-Abelian Relational Model FINAL)")
plt.legend()
plt.grid()

plt.show()