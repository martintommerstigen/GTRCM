# ============================================================
# GTRCM_LEARN_GENERATORS_FROM_DYNAMICS.py
# ============================================================

import numpy as np

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

DIM = 2
N_STATES = 50
STEPS = 200
DT = 0.05

# ============================================================
# GENERATE STATES
# ============================================================

def random_state():
    v = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    return v / np.linalg.norm(v)

states = np.array([random_state() for _ in range(N_STATES)])

# ============================================================
# RELATIONAL DYNAMICS
# ============================================================

def relational_step(s, states):

    ds = np.zeros_like(s)

    for sj in states:
        c = np.vdot(s, sj)
        ds += c * (sj - s)

    return ds

# ============================================================
# COLLECT DATA
# ============================================================

X = []
Y = []

for s0 in states:

    s = s0.copy()

    for _ in range(STEPS):

        ds = relational_step(s, states)

        X.append(s)
        Y.append(ds)

        s = s + DT * ds
        s /= np.linalg.norm(s)

X = np.array(X)
Y = np.array(Y)

# ============================================================
# 🔥 LEARN GENERATOR G
# ============================================================

# reshape for least squares
X_mat = X.reshape(-1, DIM)
Y_mat = Y.reshape(-1, DIM)

# solve Y = X G^T
G, _, _, _ = np.linalg.lstsq(X_mat, Y_mat, rcond=None)

G = G.T

# ============================================================
# CLEAN G
# ============================================================

# hermitisk del
G = 0.5 * (G + G.conj().T)

# traceless
G -= np.trace(G)/DIM * np.eye(DIM)

# normalize
G /= np.linalg.norm(G)

print("\nLearned Generator G:")
print(G)

# ============================================================
# BUILD MULTIPLE GENERATORS
# ============================================================

generators = []

for k in range(3):
    noise = (np.random.randn(DIM,DIM) + 1j*np.random.randn(DIM,DIM))*0.05
    Gk = G + noise

    Gk = 0.5*(Gk + Gk.conj().T)
    Gk -= np.trace(Gk)/DIM * np.eye(DIM)
    Gk /= np.linalg.norm(Gk)

    generators.append(Gk)

T1, T2, T3 = generators

# ============================================================
# TEST ALGEBRA
# ============================================================

def comm(A,B):
    return A@B - B@A

print("\n[T1,T2]:")
print(comm(T1,T2))
print("\niT3:")
print(1j*T3)

# ============================================================
# CHSH TEST
# ============================================================

def bell():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

def corr(psi,A,B):
    return np.real(np.conj(psi) @ np.kron(A,B) @ psi)

psi = bell()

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
    print("🔥 Bell violated (LEARNED GENERATORS)")
else:
    print("❌ No violation")