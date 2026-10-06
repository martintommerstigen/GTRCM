# ============================================================
# GTRCM_FULL_PIPELINE_SU2_ISOTROPIC.py
# ============================================================

import numpy as np

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 2
DIM = N * N
STEPS = 25

J = 0.2  # styrke (samme for x,y,z)

# ============================================================
# PAULI MATRICES
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_y = np.array([[0,-1j],[1j,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

# ============================================================
# INITIAL STATE
# ============================================================

def initial_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[0] = 1.0  # start i |00>
    return psi / np.linalg.norm(psi)

# ============================================================
# HAMILTONIAN (🔥 ISOTROP SU(2))
# ============================================================

def build_hamiltonian():

    H = (
        J * np.kron(sigma_x, sigma_x) +
        J * np.kron(sigma_y, sigma_y) +
        J * np.kron(sigma_z, sigma_z)
    )

    return H

# ============================================================
# EVOLUTION
# ============================================================

def evolve(state, H):

    # førsteordens unitær approx
    new_state = state - 1j * (H @ state)

    new_state /= np.linalg.norm(new_state)

    return new_state

# ============================================================
# GENERATE STATE
# ============================================================

def generate_state():

    psi = initial_state()
    H = build_hamiltonian()

    for _ in range(STEPS):
        psi = evolve(psi, H)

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
        print("\n🔥 Bell violated (ISOTROPIC SU(2))")
    else:
        print("\n❌ No violation")