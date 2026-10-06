# ============================================================
# GTRCM_CHSH_SCHMIDT_BALANCED.py
# ============================================================

import numpy as np

np.random.seed(42)

RUNS = 5000

# ============================================================
# 1. BASIC QM SETUP
# ============================================================

def rotation(theta):
    return np.array([
        [np.cos(theta), np.sin(theta)],
        [-np.sin(theta), np.cos(theta)]
    ])

ket0 = np.array([1, 0], dtype=complex)
ket1 = np.array([0, 1], dtype=complex)

# ============================================================
# 2. BUILD RELATIONAL LAPLACIAN
# ============================================================

def build_laplacian(N=20, D_dim=8):
    s = np.random.randn(N, D_dim) + 1j * np.random.randn(N, D_dim)

    for i in range(N):
        s[i] /= np.linalg.norm(s[i])

    W = np.zeros((N, N), dtype=complex)

    for i in range(N):
        for j in range(N):
            if i == j:
                continue

            c = np.vdot(s[i], s[j])
            amp = np.abs(c)
            phase = np.angle(c)

            W[i, j] = (amp**2) * np.exp(1j * phase)

    # Hermitisk
    W = 0.5 * (W + W.conj().T)

    D = np.diag(np.sum(np.real(W), axis=1))
    L = D - np.real(W)

    return L

# ============================================================
# 3. EXTRACT STATE WITH BALANCED SCHMIDT
# ============================================================

def get_state_from_L(L):
    eigvals, eigvecs = np.linalg.eigh(L)

    psi = eigvecs[:, 1]

    # ta 4 komponenter
    psi4 = psi[:4]

    # reshape til 2x2
    psi_mat = psi4.reshape(2, 2)

    # Schmidt (SVD)
    U, S, Vh = np.linalg.svd(psi_mat)

    # 🔥 ORIGINAL
    print("\nOriginal Schmidt:", S)

    # 🔥 TVING BALANSE (maks entanglement test)
    S_bal = np.array([1.0, 1.0])

    psi_ent = (
        S_bal[0] * np.kron(U[:, 0], Vh[0, :]) +
        S_bal[1] * np.kron(U[:, 1], Vh[1, :])
    )

    psi_ent /= np.linalg.norm(psi_ent)

    print("Balanced Schmidt:", S_bal)

    return psi_ent

# ============================================================
# 4. PROJECTOR
# ============================================================

def projector(theta, outcome, qubit):
    R = rotation(theta)
    basis = R @ (ket0 if outcome == 0 else ket1)

    if qubit == 0:
        vec0 = np.kron(basis, ket0)
        vec1 = np.kron(basis, ket1)
    else:
        vec0 = np.kron(ket0, basis)
        vec1 = np.kron(ket1, basis)

    P = np.outer(vec0, np.conj(vec0)) + np.outer(vec1, np.conj(vec1))
    return P

# ============================================================
# 5. MEASUREMENT
# ============================================================

def measure_and_collapse(state, theta, qubit):
    probs = []
    projectors = []

    for outcome in [0, 1]:
        P = projector(theta, outcome, qubit)
        prob = np.real(np.conj(state) @ P @ state)
        probs.append(prob)
        projectors.append(P)

    probs = np.array(probs)
    probs /= np.sum(probs)

    outcome = np.random.choice([0, 1], p=probs)

    P = projectors[outcome]
    new_state = P @ state
    new_state /= np.linalg.norm(new_state)

    return outcome, new_state

# ============================================================
# 6. RUN PAIR
# ============================================================

def run_pair(theta_A, theta_B, psi_init):
    results = []

    for _ in range(RUNS):
        psi = psi_init.copy()

        a, psi = measure_and_collapse(psi, theta_A, 0)
        b, psi = measure_and_collapse(psi, theta_B, 1)

        val_a = 1 if a == 0 else -1
        val_b = 1 if b == 0 else -1

        results.append(val_a * val_b)

    return np.mean(results)

# ============================================================
# 7. CHSH
# ============================================================

def chsh(psi):

    a  = 0
    a2 = np.pi / 4

    b  = np.pi / 8
    b2 = -np.pi / 8

    E_ab   = run_pair(a,  b, psi)
    E_ab2  = run_pair(a,  b2, psi)
    E_a2b  = run_pair(a2, b, psi)
    E_a2b2 = run_pair(a2, b2, psi)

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
# 8. MAIN
# ============================================================

if __name__ == "__main__":

    L = build_laplacian()

    psi = get_state_from_L(L)

    print("\nState norm:", np.linalg.norm(psi))
    print("State:", psi)

    S = chsh(psi)

    if S > 2:
        print("\n🔥 Bell violated (balanced Schmidt)")
    else:
        print("\n❌ No violation")