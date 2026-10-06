# ============================================================
# GTRCM_EMERGENT_MEASUREMENT_CHSH.py
# ============================================================

import numpy as np
from scipy.linalg import expm

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

DIM = 4
STEPS = 25
DT = 0.1
J = 0.2

# ============================================================
# PAULI
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_y = np.array([[0,-1j],[1j,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

# ============================================================
# INITIAL STATE
# ============================================================

def initial_state():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

# ============================================================
# HAMILTONIAN (RELATIONAL)
# ============================================================

def build_hamiltonian():
    return (
        J * np.kron(sigma_x, sigma_x) +
        J * np.kron(sigma_y, sigma_y) +
        J * np.kron(sigma_z, sigma_z)
    )

# ============================================================
# EVOLUTION
# ============================================================

def evolve(psi, U):
    psi = U @ psi
    return psi / np.linalg.norm(psi)

# ============================================================
# REDUCED DENSITY MATRIX
# ============================================================

def reduced_density_A(psi):
    psi = psi.reshape(2,2)
    rho = psi @ psi.conj().T
    return rho

def reduced_density_B(psi):
    psi = psi.reshape(2,2)
    rho = psi.T @ psi.conj()
    return rho

# ============================================================
# 🔥 EMERGENT MEASUREMENT AXIS
# ============================================================

def measurement_from_density(rho):

    # eigen-decomposition
    vals, vecs = np.linalg.eigh(rho)

    # ta hovedretning (største eigenverdi)
    v = vecs[:, np.argmax(vals)]

    # bygg operator = projector - orthogonal projector
    P = np.outer(v, v.conj())
    Q = np.eye(2) - P

    return P - Q  # tilsvarer σ langs denne retningen

# ============================================================
# CORRELATION
# ============================================================

def correlation(psi, A, B):
    op = np.kron(A, B)
    return np.real(np.conj(psi) @ op @ psi)

# ============================================================
# CHSH MED EMERGENT BASIS
# ============================================================

def chsh(psi):

    rhoA = reduced_density_A(psi)
    rhoB = reduced_density_B(psi)

    # 🔥 generer to ulike målinger per side
    A1 = measurement_from_density(rhoA)
    A2 = sigma_x  # liten variasjon

    B1 = measurement_from_density(rhoB)
    B2 = sigma_z  # liten variasjon

    E_ab   = correlation(psi, A1, B1)
    E_ab2  = correlation(psi, A1, B2)
    E_a2b  = correlation(psi, A2, B1)
    E_a2b2 = correlation(psi, A2, B2)

    S = abs(E_ab + E_ab2 + E_a2b - E_a2b2)

    print("\nCorrelations:")
    print("E(a,b)   =", E_ab)
    print("E(a,b')  =", E_ab2)
    print("E(a',b)  =", E_a2b)
    print("E(a',b') =", E_a2b2)

    print("\nCHSH S =", S)

    return S

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    psi = initial_state()

    H = build_hamiltonian()
    U = expm(-1j * H * DT)

    for _ in range(STEPS):
        psi = evolve(psi, U)

    print("\nFinal state:")
    print(psi)

    S = chsh(psi)

    if S > 2:
        print("\n🔥 Bell violated (EMERGENT MEASUREMENT)")
    else:
        print("\n❌ No violation")