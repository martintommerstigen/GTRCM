# ============================================================
# GTRCM_CHSH_GLOBAL_MEASUREMENT_FIXED.py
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
# HAMILTONIAN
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
# DENSITY
# ============================================================

def density_matrix(psi):
    return np.outer(psi, psi.conj())

# ============================================================
# 🔥 GLOBAL → LOCAL OBSERVABLE
# ============================================================

def extract_local_operator(rho_matrix, subsystem=0):

    # --- tensor versjon for partial trace ---
    rho_tensor = rho_matrix.reshape(2,2,2,2)

    if subsystem == 0:
        rho_local = np.einsum('ijik->jk', rho_tensor)
    else:
        rho_local = np.einsum('iijk->jk', rho_tensor)

    # --- prøv lokal Bloch-vektor ---
    bx = np.real(np.trace(rho_local @ sigma_x))
    by = np.real(np.trace(rho_local @ sigma_y))
    bz = np.real(np.trace(rho_local @ sigma_z))

    vec = np.array([bx, by, bz])
    norm = np.linalg.norm(vec)

    # 🔥 fallback → GLOBAL struktur (HER VAR BUGEN)
    if norm < 1e-8:

        bx = np.real(np.trace(rho_matrix @ np.kron(sigma_x, sigma_x)))
        by = np.real(np.trace(rho_matrix @ np.kron(sigma_y, sigma_y)))
        bz = np.real(np.trace(rho_matrix @ np.kron(sigma_z, sigma_z)))

        vec = np.array([bx, by, bz])
        norm = np.linalg.norm(vec)

    vec /= norm

    A = vec[0]*sigma_x + vec[1]*sigma_y + vec[2]*sigma_z

    return A

# ============================================================
# CORRELATION
# ============================================================

def correlation(psi, A, B):
    return np.real(np.conj(psi) @ np.kron(A, B) @ psi)

# ============================================================
# CHSH
# ============================================================

def chsh(psi):

    rho = density_matrix(psi)

    A1 = extract_local_operator(rho, 0)
    B1 = extract_local_operator(rho, 1)

    # små variasjoner (ikke hardkodet vinkel)
    eps = 0.25

    A2 = np.cos(eps)*A1 + np.sin(eps)*sigma_x
    B2 = np.cos(eps)*B1 + np.sin(eps)*sigma_z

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
        print("\n🔥 Bell violated (GLOBAL MEASUREMENT)")
    else:
        print("\n❌ No violation")