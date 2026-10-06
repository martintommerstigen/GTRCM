# ============================================================
# GTRCM_ENTANGLEMENT_TEST_v3.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

N = 2
DIM = N * N
RUNS = 4000
NOISE_SCALE = 0.7

def idx(a, b):
    return a * N + b

def bell_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[idx(0,0)] = 1/np.sqrt(2)
    psi[idx(1,1)] = 1/np.sqrt(2)
    return psi

# 🔥 NYTT: SEPARAT miljø per subsystem
def generate_env():
    env_A = np.random.randn(N)
    env_B = np.random.randn(N)
    return env_A, env_B

def relational_amplitudes(state, env_A, env_B):
    A = np.zeros(DIM, dtype=complex)

    for i in range(DIM):
        total = 0+0j

        ai, bi = divmod(i, N)

        for j in range(DIM):
            aj, bj = divmod(j, N)

            # 🔥 RELASJON
            same_a = 1 if ai == aj else -1
            same_b = 1 if bi == bj else -1

            correlation = same_a * same_b

            # 🔥 FASE FRA FELLES STRUKTUR
            phase_A = env_A[ai] - env_A[aj]
            phase_B = env_B[bi] - env_B[bj]

            phase = np.exp(1j * (phase_A + phase_B) * correlation * 0.5)

            total += state[j] * phase

        A[i] = total

    return A

def collapse(state):
    env_A, env_B = generate_env()
    A = relational_amplitudes(state, env_A, env_B)
    I = np.abs(A)**2

    P = I / np.sum(I)
    choice = np.random.choice(DIM, p=P)

    a = choice // N
    b = choice % N

    return a, b

def run():
    joint_counts = np.zeros((N,N))

    for _ in range(RUNS):
        state = bell_state()
        a, b = collapse(state)
        joint_counts[a,b] += 1

    joint_probs = joint_counts / RUNS

    print("\nJoint probabilities:")
    print(joint_probs)

    return joint_probs

joint = run()

plt.imshow(joint, cmap='viridis')
plt.colorbar()
plt.title("Joint Measurement Distribution")
plt.xlabel("Qubit B")
plt.ylabel("Qubit A")
plt.show()