# ============================================================
# GTRCM_FULL_PIPELINE_SU2_UNITARY.py
# ============================================================

import numpy as np
from scipy.linalg import expm

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 2
DIM = N * N
STEPS = 25
DT = 0.1

J = 0.2

# ============================================================
# PAULI MATRICES
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_y = np.array([[0,-1j],[1j,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

# ============================================================
# INITIAL STATE (🔥 viktig)
# ============================================================

def initial_state():
    psi = np.zeros(DIM, dtype=complex)

    # Bell-superposisjon
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)

    return psi

# ============================================================
# HAMILTONIAN (ISOTROP SU(2))
# ============================================================

def build_hamiltonian():

    H = (
        J * np.kron(sigma_x, sigma_x) +
        J * np.kron(sigma_y, sigma_y) +
        J * np.kron(sigma_z, sigma_z)
    )

    return H

# ============================================================
# EVOLUTION (🔥 ekte unitær)
# ============================================================

def evolve(state, U):
    new_state = U @ state
    new_state /= np.linalg.norm(new_state)
    return new_state

# ============================================================
# GENERATE STATE
# ============================================================

def generate_state():

    psi = initial_state()
    H = build_hamiltonian()

    # unitær operator
    U = expm(-1j * H * DT)

    for _ in range(STEPS):
        psi = evolve(psi, U)

    return psi

# ============================================================
# MEASUREMENT OPERATORS
# ============================================================

def measurement_operator(theta):
    return np.cos(theta)*sigma_z + np.sin(theta)*sigma_x

# ============================================================
# CORRELATION
# ============================================================

def correlation(psi, thetaA, thetaB):

    A = measurement_operator(thetaA)
    B = measurement_operator(thetaB)

    op = np.kron(A, B)

    return np.real(np.conj(psi) @ op @ psi)

# ============================================================
# CHSH
# ============================================================

def chsh(psi):

    a  = 0
    a2 = np.pi/4

    b  = np.pi/8
    b2 = -np.pi/8

    E_ab   = correlation(psi, a,  b)
    E_ab2  = correlation(psi, a,  b2)
    E_a2b  = correlation(psi, a2, b)
    E_a2b2 = correlation(psi, a2, b2)

    S = abs(E_ab + E_ab2 + E_a2b - E_a2b2)

    print("\nCorrelations:")
    print("E(a,b)   =", E_ab)
    print("E(a,b')  =", E_ab2)
    print("E(a',b)  =", E_a2b)
    print("E(a',b') =", E_a2b2)

    print("\nCHSH S =", S)
    print("Expected QM ≈ 2.82")

    return S

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    psi = generate_state()

    print("\nFinal state:")
    print(psi)
    print("Norm:", np.linalg.norm(psi))

    S = chsh(psi)

    if S > 2:
        print("\n🔥 Bell violated (UNITARY SU(2))")
    else:
        print("\n❌ No violation")