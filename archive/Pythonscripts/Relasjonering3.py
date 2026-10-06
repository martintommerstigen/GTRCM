import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# CONFIG
# ----------------------------
N = 300
DIM = 16

ALPHA = 0.05
BETA = 0.01
ENTROPY = 0.01

LOCAL_K = 12   # kun nærmeste naboer

STEPS = 1000


# ----------------------------
# INIT (flere frø)
# ----------------------------
def init():
    T = np.random.randn(N, DIM)

    # lag 3 separate startgrupper
    for i in range(N):
        if i < N//3:
            T[i] += np.array([3,0,0] + [0]*(DIM-3))
        elif i < 2*N//3:
            T[i] += np.array([0,3,0] + [0]*(DIM-3))
        else:
            T[i] += np.array([0,0,3] + [0]*(DIM-3))

    T /= np.linalg.norm(T, axis=1, keepdims=True)
    energy = np.ones(N) * 5.0
    return T, energy


# ----------------------------
# COHERENCE
# ----------------------------
def coherence(a, b):
    return np.dot(a, b) / (np.linalg.norm(a)*np.linalg.norm(b) + 1e-8)


# ----------------------------
# STEP
# ----------------------------
def step(T, energy):
    next_T = np.copy(T)

    for i in range(N):

        # lokalitet: velg nærmeste naboer
        dists = np.linalg.norm(T - T[i], axis=1)
        idx = np.argsort(dists)[1:LOCAL_K+1]

        interaction = np.zeros(DIM)
        coh_sum = 0

        for j in idx:
            cij = coherence(T[i], T[j])
            k = (1 - abs(cij))

            direction = T[j] - T[i]
            dist = np.linalg.norm(direction)
            if dist > 0:
                direction /= dist

            interaction += direction * k
            coh_sum += cij

        C_i = coh_sum / LOCAL_K

        updated = (
            T[i]
            + ALPHA * interaction
            - BETA * T[i] * (1 - C_i)
        )

        n = np.linalg.norm(updated)
        if n > 0:
            updated /= n

        next_T[i] = updated

        # energi
        coh_eff = abs(C_i)
        energy[i] += (coh_eff * 0.4) - (ENTROPY * energy[i])

        if energy[i] < 0:
            next_T[i] = np.random.randn(DIM)
            next_T[i] /= np.linalg.norm(next_T[i])
            energy[i] = 2.0

    return next_T, energy


# ----------------------------
# RUN
# ----------------------------
T, energy = init()

plt.ion()

for s in range(STEPS):
    T, energy = step(T, energy)

    if s % 10 == 0:
        plt.clf()
        plt.scatter(T[:,0], T[:,1], c=energy, cmap='plasma')
        plt.title(f"Step {s}")
        plt.xlim(-1,1)
        plt.ylim(-1,1)
        plt.pause(0.01)

plt.ioff()
plt.show()