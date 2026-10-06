import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# PARAMETERS
# ----------------------------
N = 64
DIM = 3

ALPHA = 0.05
BETA = 0.02
MAX_NORM = 2.0
DT = 0.05

STEPS = 500


# ----------------------------
# INIT FIELD
# ----------------------------
def random_field():
    T = np.random.randn(N, DIM)
    norms = np.linalg.norm(T, axis=1, keepdims=True)
    return T / norms


# ----------------------------
# COHERENCE
# ----------------------------
def coherence(T):
    norms = np.linalg.norm(T, axis=1, keepdims=True)
    normed = T / (norms + 1e-8)
    return normed @ normed.T  # R_ij


# ----------------------------
# STEP FUNCTION (CORE)
# ----------------------------
def step(T):
    R = coherence(T)
    next_T = np.copy(T)

    for i in range(N):
        interaction = np.zeros(DIM)
        coherence_sum = 0.0

        for j in range(N):
            if i == j:
                continue

            cij = R[i, j]
            k = (1.0 - abs(cij))

            interaction += (T[j] - T[i]) * k
            coherence_sum += cij

        C_i = coherence_sum / (N - 1)

        updated = (
            T[i]
            + ALPHA * interaction
            - BETA * T[i] * (1.0 - C_i)
        )

        # clamp
        n = np.linalg.norm(updated)
        if n > MAX_NORM:
            updated = updated / n * MAX_NORM

        next_T[i] = updated

    return next_T


# ----------------------------
# VISUALIZATION
# ----------------------------
def visualize(T, step_idx):
    plt.clf()
    x = T[:, 0]
    y = T[:, 1]

    plt.scatter(x, y, c=np.linalg.norm(T, axis=1), cmap="viridis")
    plt.title(f"Step {step_idx}")
    plt.xlim(-2, 2)
    plt.ylim(-2, 2)
    plt.pause(0.01)


# ----------------------------
# RUN
# ----------------------------
T = random_field()

plt.figure()

for s in range(STEPS):
    T = step(T)

    if s % 5 == 0:
        visualize(T, s)

plt.show()