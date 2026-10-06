# ============================================================
# GTRCM_FULL_PIPELINE_CHSH.py
# ============================================================

import numpy as np

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 2
DIM = N * N
RUNS = 5000
STEPS = 25
COUPLING = 0.2

# ============================================================
# BASIS
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

# ------------------------------------------------------------

def idx(a, b):
    return a * N + b

# ============================================================
# INITIAL STATE
# ============================================================

def bell_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[idx(0,0)] = 1/np.sqrt(2)
    psi[idx(1,1)] = 1/np.sqrt(2)
    return psi

# ============================================================
# HAMILTONIAN (RELATIONAL GENERATOR)
# ============================================================

def build_hamiltonian():
    H = np.zeros((DIM, DIM), dtype=complex)

    for i in range(DIM):
        ai, bi = divmod(i, N)
        partner = idx(1-ai, 1-bi)

        H[i, partner] = COUPLING
        H[partner, i] = COUPLING

    return H

# ============================================================
# EVOLUTION
# ============================================================

def evolve(state, H):
    new_state = state - 1j * (H @ state)
    new_state /= np.linalg.norm(new_state)
    return new_state

# ============================================================
# GET FINAL STATE
# ============================================================

def generate_state():
    state = bell_state()
    H = build_hamiltonian()

    for _ in range(STEPS):
        state = evolve(state, H)

    return state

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
        print("\n🔥 Bell violated (FULL PIPELINE)")
    else:
        print("\n❌ No violation")