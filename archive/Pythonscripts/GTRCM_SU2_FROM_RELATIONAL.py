# ============================================================
# GTRCM_SU2_FROM_RELATIONAL.py
# ============================================================

import numpy as np

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 200     # antall relasjonelle samples
DIM = 2     # SU(2)-kandidat

# ============================================================
# GENERATE STATES
# ============================================================

def random_state():
    v = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    return v / np.linalg.norm(v)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# BUILD RELATIONAL OPERATORS
# ============================================================

# Kovarians-lignende struktur
C = np.zeros((DIM, DIM), dtype=complex)

for i in range(N):
    for j in range(N):
        w = np.vdot(states[i], states[j])
        C += w * np.outer(states[i], states[j].conj())

C /= N*N

# ============================================================
# EKSTRAHER 3 GENERATORER
# ============================================================

# Real + imag + anti-sym struktur
T1 = np.real(C)
T2 = np.imag(C)

# tredje generator fra commutator
T3 = 1j * (T1 @ T2 - T2 @ T1)

# normaliser
def normalize(M):
    return M / np.linalg.norm(M)

T1 = normalize(T1)
T2 = normalize(T2)
T3 = normalize(T3)

# ============================================================
# TEST ALGEBRA
# ============================================================

def comm(A, B):
    return A @ B - B @ A

print("\nCommutators:")

print("[T1,T2] ≈ iT3 ?")
print(comm(T1,T2))
print("\niT3:")
print(1j*T3)

print("\n[T2,T3] ≈ iT1 ?")
print(comm(T2,T3))
print("\niT1:")
print(1j*T1)

print("\n[T3,T1] ≈ iT2 ?")
print(comm(T3,T1))
print("\niT2:")
print(1j*T2)

# ============================================================
# TEST SOM OBSERVABLES (CHSH)
# ============================================================

def bell_state():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

def correlation(psi, A, B):
    return np.real(np.conj(psi) @ np.kron(A, B) @ psi)

psi = bell_state()

# bruk relasjonelle generatorer
A1 = T1
A2 = T2

B1 = (T1 + T2) / np.linalg.norm(T1 + T2)
B2 = (T1 - T2) / np.linalg.norm(T1 - T2)

E_ab   = correlation(psi, A1, B1)
E_ab2  = correlation(psi, A1, B2)
E_a2b  = correlation(psi, A2, B1)
E_a2b2 = correlation(psi, A2, B2)

S = abs(E_ab + E_ab2 + E_a2b - E_a2b2)

print("\nCHSH S =", S)

if S > 2:
    print("🔥 Bell violated (RELATIONAL SU2)")
else:
    print("❌ No violation")