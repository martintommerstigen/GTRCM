# ============================================================
# GTRCM_SU2_FROM_DYNAMICS.py
# ============================================================

import numpy as np
from scipy.linalg import expm

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

DIM = 2
N = 50

# ============================================================
# STATES
# ============================================================

def random_state():
    v = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    return v / np.linalg.norm(v)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# RELATIONAL HAMILTONIAN
# ============================================================

H = np.zeros((DIM, DIM), dtype=complex)

for i in range(N):
    for j in range(N):
        c = np.vdot(states[i], states[j])
        H += c * np.outer(states[i], states[j].conj())

H = 0.5 * (H + H.conj().T)

# ============================================================
# GENERATOR VIA SMALL ROTATIONS
# ============================================================

eps = 1e-3

U = expm(-1j * H * eps)

# basis states
e1 = np.array([1,0], dtype=complex)
e2 = np.array([0,1], dtype=complex)

# hvordan basis endres
d1 = (U @ e1 - e1) / eps
d2 = (U @ e2 - e2) / eps

# bygg generator
T = np.column_stack([d1, d2])

# hermitisk del
T = 0.5 * (T + T.conj().T)

# traceless
T -= np.trace(T)/DIM * np.eye(DIM)

# normaliser
T /= np.linalg.norm(T)

# ============================================================
# BYGG FLERE GENERATORER
# ============================================================

generators = []

for k in range(3):
    noise = (np.random.randn(DIM,DIM) + 1j*np.random.randn(DIM,DIM))*0.01
    Hk = H + noise
    Uk = expm(-1j * Hk * eps)

    d1 = (Uk @ e1 - e1)/eps
    d2 = (Uk @ e2 - e2)/eps

    Tk = np.column_stack([d1, d2])
    Tk = 0.5*(Tk + Tk.conj().T)
    Tk -= np.trace(Tk)/DIM * np.eye(DIM)
    Tk /= np.linalg.norm(Tk)

    generators.append(Tk)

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