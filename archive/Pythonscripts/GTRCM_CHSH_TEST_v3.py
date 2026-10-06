# ============================================================
# GTRCM_CHSH_TEST_v3.py
# ============================================================

import numpy as np

np.random.seed(42)

RUNS = 5000

# ------------------------------------------------------------
# Rotation
# ------------------------------------------------------------

def rotation(theta):
    return np.array([
        [np.cos(theta), np.sin(theta)],
        [-np.sin(theta), np.cos(theta)]
    ])

# ------------------------------------------------------------
# Basis vectors
# ------------------------------------------------------------

ket0 = np.array([1,0], dtype=complex)
ket1 = np.array([0,1], dtype=complex)

# ------------------------------------------------------------
# Bell state
# ------------------------------------------------------------

def bell_state():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

# ------------------------------------------------------------
# Build projector (FIXED)
# ------------------------------------------------------------

def projector(theta, outcome, qubit):
    R = rotation(theta)

    rotated = R @ (ket0 if outcome == 0 else ket1)

    P = np.zeros((4,4), dtype=complex)

    # bygg riktig 4D basis eksplisitt
    for b in [0,1]:
        for a in [0,1]:
            if qubit == 0:
                vec = np.kron(rotated, ket0 if b == 0 else ket1)
            else:
                vec = np.kron(ket0 if a == 0 else ket1, rotated)

            P += np.outer(vec, np.conj(vec))

    return P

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

    return np.random.choice([0,1], p=probs)

# ------------------------------------------------------------
# Correlations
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