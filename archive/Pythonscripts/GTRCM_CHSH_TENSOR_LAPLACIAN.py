# ============================================================
# GTRCM_CHSH_TENSOR_LAPLACIAN.py
# ============================================================

import numpy as np

np.random.seed(42)

RUNS = 5000

# ============================================================
# 1. BASIS
# ============================================================

ket0 = np.array([1, 0], dtype=complex)
ket1 = np.array([0, 1], dtype=complex)

def rotation(theta):
    return np.array([
        [np.cos(theta), np.sin(theta)],
        [-np.sin(theta), np.cos(theta)]
    ])

# ============================================================
# 2. BUILD LOCAL STATES (A og B separat)
# ============================================================

def build_local_states(N=10, D=2):
    s = np.random.randn(N, D) + 1j * np.random.randn(N, D)
    for i in range(N):
        s[i] /= np.linalg.norm(s[i])
    return s

# ============================================================
# 3. RELATIONAL KERNEL (lokal)
# ============================================================

def relational_matrix(s):
    N = len(s)
    W = np.zeros((N, N), dtype=complex)

    for i in range(N):
        for j in range(N):
            if i == j:
                continue

            c = np.vdot(s[i], s[j])
            W[i, j] = np.abs(c)**2 * np.exp(1j * np.angle(c))

    return 0.5 * (W + W.conj().T)

# ============================================================
# 4. TENSOR RELATIONAL STRUCTURE
# ============================================================

def tensor_laplacian():

    sA = build_local_states()
    sB = build_local_states()

    WA = relational_matrix(sA)
    WB = relational_matrix(sB)

    # 🔥 KRITISK: tensor produkt
    W = np.kron(WA, WB)

    D = np.diag(np.sum(np.real(W), axis=1))
    L = D - np.real(W)

    return L

# ============================================================
# 5. EXTRACT STATE
# ============================================================

def get_state(L):

    eigvals, eigvecs = np.linalg.eigh(L)

    psi = eigvecs[:, 1]  # laveste ikke-trivielle

    psi = psi[:4]  # 2 qubits

    psi /= np.linalg.norm(psi)

    return psi

# ============================================================
# 6. PROJECTOR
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
# 7. MEASUREMENT
# ============================================================

def measure(state, theta, qubit):

    probs = []
    projectors = []

    for outcome in [0,1]:
        P = projector(theta, outcome, qubit)
        prob = np.real(np.conj(state) @ P @ state)
        probs.append(prob)
        projectors.append(P)

    probs = np.array(probs)
    probs /= np.sum(probs)

    outcome = np.random.choice([0,1], p=probs)

    P = projectors[outcome]
    new_state = P @ state
    new_state /= np.linalg.norm(new_state)

    return outcome, new_state

# ============================================================
# 8. RUN PAIR
# ============================================================

def run_pair(theta_A, theta_B, psi_init):

    vals = []

    for _ in range(RUNS):

        psi = psi_init.copy()

        a, psi = measure(psi, theta_A, 0)
        b, psi = measure(psi, theta_B, 1)

        va = 1 if a == 0 else -1
        vb = 1 if b == 0 else -1

        vals.append(va * vb)

    return np.mean(vals)

# ============================================================
# 9. CHSH
# ============================================================

def chsh(psi):

    a  = 0
    a2 = np.pi/4

    b  = np.pi/8
    b2 = -np.pi/8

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
# 10. MAIN
# ============================================================

if __name__ == "__main__":

    L = tensor_laplacian()

    psi = get_state(L)

    print("\nState:", psi)
    print("Norm:", np.linalg.norm(psi))

    S = chsh(psi)

    if S > 2:
        print("\n🔥 Bell violated (tensor structure)")
    else:
        print("\n❌ No violation")