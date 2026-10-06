# ============================================================
# GTRCM_SU2_FROM_RELATIONAL_EIGEN.py
# ============================================================

import numpy as np

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 200
DIM = 2

# ============================================================
# STATES
# ============================================================

def random_state():
    v = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    return v / np.linalg.norm(v)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# RELATIONAL MATRIX (STATE-LEVEL)
# ============================================================

R = np.zeros((N, N), dtype=complex)

for i in range(N):
    for j in range(N):
        R[i,j] = np.vdot(states[i], states[j])

# ============================================================
# OPERATOR MODES
# ============================================================

# bygg operatorbank
ops = []

for k in range(N):
    psi = states[k]
    ops.append(np.outer(psi, psi.conj()))

ops = np.array(ops)

# ============================================================
# KOVARIANS I OPERATORROM
# ============================================================

# flatten operatorer
X = np.array([op.flatten() for op in ops])

# covariance
C = X.conj().T @ X

# ============================================================
# EIGENMODES
# ============================================================

eigvals, eigvecs = np.linalg.eigh(C)

# ta de 3 største ikke-trivielle
idx = np.argsort(eigvals)[-4:-1]

generators = []

for i in idx:
    vec = eigvecs[:, i]
    M = vec.reshape(DIM, DIM)

    # hermitisk del
    M = 0.5 * (M + M.conj().T)

    # traceless
    M -= np.trace(M)/DIM * np.eye(DIM)

    # normaliser
    M /= np.linalg.norm(M)

    generators.append(M)

T1, T2, T3 = generators

# ============================================================
# TEST ALGEBRA
# ============================================================

def comm(A,B):
    return A@B - B@A

print("\nCheck SU(2)-like:")

print("\n[T1,T2]:")
print(comm(T1,T2))
print("\niT3:")
print(1j*T3)

# ============================================================
# CHSH TEST
# ============================================================

def bell_state():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

def corr(psi, A, B):
    return np.real(np.conj(psi) @ np.kron(A,B) @ psi)

psi = bell_state()

A1 = T1
A2 = T2

B1 = (T1 + T2)/np.linalg.norm(T1+T2)
B2 = (T1 - T2)/np.linalg.norm(T1-T2)

S = abs(
    corr(psi,A1,B1)
  + corr(psi,A1,B2)
  + corr(psi,A2,B1)
  - corr(psi,A2,B2)
)

print("\nCHSH S =", S)

if S > 2:
    print("🔥 Bell violated (EIGEN RELATIONAL)")
else:
    print("❌ No violation")