# ============================================================
# GTRCM_CHSH_TENSOR_INTERACTING.py
# ============================================================

import numpy as np

np.random.seed(42)
RUNS = 5000

ket0 = np.array([1,0], dtype=complex)
ket1 = np.array([0,1], dtype=complex)

def rotation(theta):
    return np.array([
        [np.cos(theta), np.sin(theta)],
        [-np.sin(theta), np.cos(theta)]
    ])

# ------------------------------------------------------------
# LOCAL STATES
# ------------------------------------------------------------

def build_states(N=10):
    s = np.random.randn(N,2) + 1j*np.random.randn(N,2)
    for i in range(N):
        s[i] /= np.linalg.norm(s[i])
    return s

# ------------------------------------------------------------
# RELATIONAL
# ------------------------------------------------------------

def relational(s):
    N = len(s)
    W = np.zeros((N,N), dtype=complex)

    for i in range(N):
        for j in range(N):
            if i == j: continue
            c = np.vdot(s[i], s[j])
            W[i,j] = np.abs(c)**2 * np.exp(1j*np.angle(c))

    return 0.5*(W + W.conj().T)

# ------------------------------------------------------------
# INTERACTING TENSOR
# ------------------------------------------------------------

def build_L():

    sA = build_states()
    sB = build_states()

    WA = relational(sA)
    WB = relational(sB)

    N = len(sA)

    # base tensor
    W = np.kron(WA, WB)

    # 🔥 INTERACTION TERM
    eps = 0.2

    W_int = np.zeros_like(W, dtype=complex)

    for i in range(N):
        for j in range(N):
            for k in range(N):
                for l in range(N):

                    idx1 = i*N + k
                    idx2 = j*N + l

                    cA = np.vdot(sA[i], sA[j])
                    cB = np.vdot(sB[k], sB[l])

                    cross = cA * cB

                    W_int[idx1, idx2] = np.abs(cross)**2 * np.exp(1j*np.angle(cross))

    W = W + eps * W_int
    W = 0.5*(W + W.conj().T)

    D = np.diag(np.sum(np.real(W), axis=1))
    L = D - np.real(W)

    return L

# ------------------------------------------------------------
# STATE
# ------------------------------------------------------------

def get_state(L):
    eigvals, eigvecs = np.linalg.eigh(L)
    psi = eigvecs[:,1][:4]
    psi /= np.linalg.norm(psi)
    return psi

# ------------------------------------------------------------
# MEASURE
# ------------------------------------------------------------

def projector(theta, outcome, qubit):
    R = rotation(theta)
    basis = R @ (ket0 if outcome==0 else ket1)

    if qubit==0:
        v0 = np.kron(basis, ket0)
        v1 = np.kron(basis, ket1)
    else:
        v0 = np.kron(ket0, basis)
        v1 = np.kron(ket1, basis)

    return np.outer(v0,v0.conj()) + np.outer(v1,v1.conj())

def measure(state, theta, qubit):
    probs=[]
    P_list=[]

    for o in [0,1]:
        P = projector(theta,o,qubit)
        p = np.real(state.conj()@P@state)
        probs.append(p)
        P_list.append(P)

    probs = np.array(probs)
    probs /= probs.sum()

    o = np.random.choice([0,1], p=probs)

    new = P_list[o] @ state
    new /= np.linalg.norm(new)

    return o,new

# ------------------------------------------------------------
# RUN
# ------------------------------------------------------------

def run_pair(tA,tB,psi0):
    vals=[]
    for _ in range(RUNS):
        psi = psi0.copy()
        a,psi = measure(psi,tA,0)
        b,psi = measure(psi,tB,1)

        va = 1 if a==0 else -1
        vb = 1 if b==0 else -1

        vals.append(va*vb)

    return np.mean(vals)

# ------------------------------------------------------------
# CHSH
# ------------------------------------------------------------

def chsh(psi):

    a=0
    a2=np.pi/4
    b=np.pi/8
    b2=-np.pi/8

    Eab   = run_pair(a,b,psi)
    Eab2  = run_pair(a,b2,psi)
    Ea2b  = run_pair(a2,b,psi)
    Ea2b2 = run_pair(a2,b2,psi)

    S = abs(Eab + Eab2 + Ea2b - Ea2b2)

    print("\nS =", S)
    return S

# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__=="__main__":

    L = build_L()
    psi = get_state(L)

    print("State:", psi)

    S = chsh(psi)

    if S>2:
        print("🔥 Bell violated")
    else:
        print("❌ No violation")