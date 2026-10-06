# ============================================================
# GTRCM_UNITARY_RELATIONAL.py
# ============================================================

import numpy as np
from scipy.linalg import expm

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

DIM = 2
N = 50
STEPS = 50
DT = 0.05

# ============================================================
# STATES
# ============================================================

def random_state():
    v = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    return v / np.linalg.norm(v)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# 🔥 RELATIONAL HAMILTONIAN (CORE FIX)
# ============================================================

def relational_hamiltonian(s, states):

    H = np.zeros((DIM, DIM), dtype=complex)

    for sj in states:
        c = np.vdot(s, sj)
        H += c * np.outer(sj, sj.conj())

    # 🔥 KRITISK: hermitisk projeksjon
    H = 0.5 * (H + H.conj().T)

    # traceless (fjerner global fase)
    H -= np.trace(H)/DIM * np.eye(DIM)

    return H

# ============================================================
# EVOLUTION (UNITARY)
# ============================================================

def evolve(s, states):

    H = relational_hamiltonian(s, states)

    U = expm(-1j * H * DT)

    s_new = U @ s
    return s_new / np.linalg.norm(s_new)

# ============================================================
# GENERATE FINAL STATE
# ============================================================

s = random_state()

for _ in range(STEPS):
    s = evolve(s, states)

print("\nFinal state:")
print(s)

# ============================================================
# BUILD GENERATORS FROM LOCAL H
# ============================================================

generators = []

for k in range(3):

    sk = random_state()

    Hk = relational_hamiltonian(sk, states)

    # normaliser
    Hk /= np.linalg.norm(Hk)

    generators.append(Hk)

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
    print("🔥 Bell violated (UNITARY RELATIONAL)")
else:
    print("❌ No violation")