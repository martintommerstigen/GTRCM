# ============================================================
# GTRCM_CHSH_TEST.py
# ============================================================
#
# 🔥 EKTE TEST:
# Lokal måling + roterte basiser → CHSH
#
# ============================================================

import numpy as np

np.random.seed(42)

RUNS = 5000

# ------------------------------------------------------------
# Basis-rotasjon
# ------------------------------------------------------------

def rotation(theta):
    return np.array([
        [np.cos(theta), np.sin(theta)],
        [-np.sin(theta), np.cos(theta)]
    ])

# ------------------------------------------------------------
# Bell state |00> + |11>
# ------------------------------------------------------------

def bell_state():
    psi = np.zeros(4, dtype=complex)
    psi[0] = 1/np.sqrt(2)
    psi[3] = 1/np.sqrt(2)
    return psi

# ------------------------------------------------------------
# Måling av én qubit (partial measurement)
# ------------------------------------------------------------

def measure(state, theta, qubit):
    R = rotation(theta)

    probs = np.zeros(2)

    for outcome in [0, 1]:
        projector = np.zeros((4,4), dtype=complex)

        for a in [0,1]:
            for b in [0,1]:
                idx = a*2 + b

                vec = np.array([0,0], dtype=complex)
                vec[outcome] = 1

                if qubit == 0:
                    basis = np.kron(R @ vec, np.eye(2)[:,b])
                else:
                    basis = np.kron(np.eye(2)[:,a], R @ vec)

                projector[idx, idx] += np.abs(basis[idx])**2

        probs[outcome] = np.real(np.conj(state) @ projector @ state)

    probs /= np.sum(probs)

    result = np.random.choice([0,1], p=probs)

    return result

# ------------------------------------------------------------
# Kjør eksperiment
# ------------------------------------------------------------

def run_pair(theta_A, theta_B):
    correlations = []

    for _ in range(RUNS):
        psi = bell_state()

        a = measure(psi, theta_A, qubit=0)
        b = measure(psi, theta_B, qubit=1)

        # map 0→+1, 1→-1
        val_a = 1 if a == 0 else -1
        val_b = 1 if b == 0 else -1

        correlations.append(val_a * val_b)

    return np.mean(correlations)

# ------------------------------------------------------------
# CHSH
# ------------------------------------------------------------

def chsh():
    # klassiske vinkler som gir maks brudd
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