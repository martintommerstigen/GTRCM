# ============================================================
# GTRCM_CHSH_TEST_v2.py
# ============================================================

import numpy as np

np.random.seed(42)

RUNS = 5000

# ------------------------------------------------------------
# Rotation matrix
# ------------------------------------------------------------

def rotation(theta):
    return np.array([
        [np.cos(theta), np.sin(theta)],
        [-np.sin(theta), np.cos(theta)]
    ])

# ------------------------------------------------------------
# Bell state
# ------------------------------------------------------------

def bell_state():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

# ------------------------------------------------------------
# Build projector properly
# ------------------------------------------------------------

def projector(theta, outcome, qubit):
    R = rotation(theta)

    vec = np.array([0,0], dtype=complex)
    vec[outcome] = 1

    rotated = R @ vec

    if qubit == 0:
        basis = np.kron(rotated, np.eye(2))
    else:
        basis = np.kron(np.eye(2), rotated)

    # 🔥 riktig projector
    return np.outer(basis, np.conj(basis))

# ------------------------------------------------------------
# Measurement
# ------------------------------------------------------------

def measure(state, theta, qubit):
    probs = []

    for outcome in [0,1]:
        P = projector(theta, outcome, qubit)
        prob = np.real(np.conj(state) @ P @ state)
        probs.append(prob)

    probs = np.array(probs)
    probs /= np.sum(probs)

    result = np.random.choice([0,1], p=probs)
    return result

# ------------------------------------------------------------
# Run correlations
# ------------------------------------------------------------

def run_pair(theta_A, theta_B):
    results = []

    for _ in range(RUNS):
        psi = bell_state()

        a = measure(psi, theta_A, 0)
        b = measure(psi, theta_B, 1)

        val_a = 1 if a == 0 else -1
        val_b = 1 if b == 0 else -1

        results.append(val_a * val_b)

    return np.mean(results)

# ------------------------------------------------------------
# CHSH
# ------------------------------------------------------------

def chsh():
    a  = 0
    a2 = np.pi/4

    b  = np.pi/8
    b2 = -np.pi/8

    E_ab   = run_pair(a,  b)
    E_ab2  = run_pair(a,  b2)
    E_a2b  = run_pair(a2, b)
    E_a2b2 = run_pair(a2, b2)

    S = abs(E_ab - E_ab2 + E_a2b + E_a2b2)

    print("\nCorrelations:")
    print("E(a,b)   =", E_ab)
    print("E(a,b')  =", E_ab2)
    print("E(a',b)  =", E_a2b)
    print("E(a',b') =", E_a2b2)

    print("\nCHSH S =", S)

    return S

# ------------------------------------------------------------

if __name__ == "__main__":
    S = chsh()

    if S > 2:
        print("\n🔥 Bell violated")
    else:
        print("\n❌ No violation")