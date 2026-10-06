# ============================================================
# GTRCM_CHSH_SU2_RELATIONAL.py
# ============================================================

import numpy as np

np.random.seed(42)
RUNS = 5000

# ============================================================
# 1. PAULI MATRICES (🔥 KRITISK)
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_y = np.array([[0,-1j],[1j,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

I = np.eye(2)

# ============================================================
# 2. BUILD RANDOM STATE
# ============================================================

def random_state():
    psi = np.random.randn(4) + 1j*np.random.randn(4)
    psi /= np.linalg.norm(psi)
    return psi

# ============================================================
# 3. RELATIONAL HAMILTONIAN (🔥 SU(2))
# ============================================================

def build_H():

    # tilfeldig kobling
    Jx = np.random.uniform(-1,1)
    Jy = np.random.uniform(-1,1)
    Jz = np.random.uniform(-1,1)

    H = (
        Jx * np.kron(sigma_x, sigma_x) +
        Jy * np.kron(sigma_y, sigma_y) +
        Jz * np.kron(sigma_z, sigma_z)
    )

    return H

# ============================================================
# 4. GROUND STATE
# ============================================================

def get_state():

    H = build_H()

    eigvals, eigvecs = np.linalg.eigh(H)

    psi = eigvecs[:,0]  # ground state

    return psi

# ============================================================
# 5. MEASUREMENT OPERATORS
# ============================================================

def measurement_operator(theta):

    return np.cos(theta)*sigma_z + np.sin(theta)*sigma_x

# ============================================================
# 6. CORRELATION
# ============================================================

def correlation(psi, thetaA, thetaB):

    A = measurement_operator(thetaA)
    B = measurement_operator(thetaB)

    op = np.kron(A,B)

    return np.real(np.conj(psi) @ op @ psi)

# ============================================================
# 7. CHSH
# ============================================================

def chsh(psi):

    a  = 0
    a2 = np.pi/4

    b  = np.pi/8
    b2 = -np.pi/8

    Eab   = correlation(psi, a,  b)
    Eab2  = correlation(psi, a,  b2)
    Ea2b  = correlation(psi, a2, b)
    Ea2b2 = correlation(psi, a2, b2)

    S = abs(Eab + Eab2 + Ea2b - Ea2b2)

    print("\nS =", S)

    return S

# ============================================================
# 8. MAIN
# ============================================================

if __name__ == "__main__":

    psi = get_state()

    print("State:", psi)

    S = chsh(psi)

    if S > 2:
        print("🔥 Bell violated (SU2)")
    else:
        print("❌ No violation")