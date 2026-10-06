import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# CONFIG
# ----------------------------
N = 200
DIM = 32

ALPHA = 0.04
BETA = 0.01
ENTROPY = 0.01

STEPS = 1000


# ----------------------------
# INIT
# ----------------------------
T = np.random.randn(N, DIM)
T = T / np.linalg.norm(T, axis=1, keepdims=True)

energy = np.ones(N) * 5.0


# ----------------------------
# COHERENCE
# ----------------------------
def coherence(a, b):
    return np.dot(a, b) / (np.linalg.norm(a)*np.linalg.norm(b) + 1e-8)


# ----------------------------
# STEP
# ----------------------------
def step(T, energy):
    N, DIM = T.shape
    next_T = np.copy(T)

    for i in range(N):

        interaction = np.zeros(DIM)
        coh_sum = 0

        for j in range(N):
            if i == j:
                continue

            cij = coherence(T[i], T[j])
            k = (1.0 - abs(cij))

            direction = T[j] - T[i]
            dist = np.linalg.norm(direction)

            if dist > 0:
                direction /= dist

            interaction += direction * k
            coh_sum += cij

        C_i = coh_sum / (N - 1)

        # update tensor
        updated = (
            T[i]
            + ALPHA * interaction
            - BETA * T[i] * (1 - C_i)
        )

        # normalize softly
        n = np.linalg.norm(updated)
        if n > 0:
            updated /= n

        next_T[i] = updated

        # ------------------------
        # ENERGY DYNAMICS
        # ------------------------
        coh_eff = abs(C_i)

        income = coh_eff * 0.5
        loss = ENTROPY * energy[i]

        energy[i] += income - loss

        if energy[i] < 0:
            # rebirth (abiogenesis)
            next_T[i] = np.random.randn(DIM)
            next_T[i] /= np.linalg.norm(next_T[i])
            energy[i] = 2.0

    return next_T, energy


# ----------------------------
# RUN
# ----------------------------
plt.ion()

for s in range(STEPS):
    T, energy = step(T, energy)

    if s % 10 == 0:
        plt.clf()
        x = T[:, 0]
        y = T[:, 1]

        plt.scatter(x, y, c=energy, cmap='plasma')
        plt.title(f"Step {s}")
        plt.xlim(-1, 1)
        plt.ylim(-1, 1)
        plt.pause(0.01)

plt.ioff()
plt.show()