# GTRCM_negentropy_test_nosklearn.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CONFIG
# -------------------------------

N = 200
DIM = 3
STEPS = 300

alpha = 0.1
beta = 0.05

CLUSTERS = 4
KMEANS_STEPS = 20

# -------------------------------
# INIT
# -------------------------------

def random_tensor():
    T = np.random.normal(0, 1, (DIM, DIM))
    T = 0.5 * (T + T.T)
    T -= np.trace(T)/DIM * np.eye(DIM)
    return T

T = np.array([random_tensor() for _ in range(N)])

# -------------------------------
# METRICS
# -------------------------------

def tensor_norm(T):
    return np.sqrt(np.sum(T*T))

def coherence(Ti, Tj):
    ni = tensor_norm(Ti)
    nj = tensor_norm(Tj)
    if ni < 1e-8 or nj < 1e-8:
        return 0
    return np.trace(Ti @ Tj) / (ni * nj)

# -------------------------------
# DYNAMICS
# -------------------------------

for step in range(STEPS):

    new_T = T.copy()

    for i in range(N):

        interaction = np.zeros((DIM, DIM))
        coh_sum = 0
        count = 0

        for j in [(i-1)%N, (i+1)%N]:

            interaction += alpha * (T[j] - T[i])

            coh_sum += coherence(T[i], T[j])
            count += 1

        Ci = coh_sum / count if count > 0 else 0

        new_T[i] = T[i] + interaction - beta * (1 - Ci) * T[i]

        # enforce constraints
        new_T[i] = 0.5 * (new_T[i] + new_T[i].T)
        new_T[i] -= np.trace(new_T[i])/DIM * np.eye(DIM)

    T = new_T

# -------------------------------
# SIMPLE K-MEANS (manual)
# -------------------------------

X = np.array([T[i].flatten() for i in range(N)])

# init centroids
centroids = X[np.random.choice(N, CLUSTERS, replace=False)]

for _ in range(KMEANS_STEPS):

    # assign
    labels = np.array([
        np.argmin([np.linalg.norm(x - c) for c in centroids])
        for x in X
    ])

    # update
    new_centroids = []
    for k in range(CLUSTERS):
        points = X[labels == k]
        if len(points) > 0:
            new_centroids.append(np.mean(points, axis=0))
        else:
            new_centroids.append(centroids[k])

    centroids = np.array(new_centroids)

# -------------------------------
# NEGENTROPY METRICS
# -------------------------------

within = []
between = []

for i in range(N):
    for j in range(i+1, N):

        c = coherence(T[i], T[j])

        if labels[i] == labels[j]:
            within.append(c)
        else:
            between.append(c)

within_mean = np.mean(within)
between_mean = np.mean(between)

print("\n--- NEGENTROPY TEST ---\n")
print(f"Within-cluster coherence : {within_mean:.4f}")
print(f"Between-cluster coherence: {between_mean:.4f}")

if within_mean > between_mean:
    print("✔ LOCAL STRUCTURE DETECTED")
else:
    print("✖ NO LOCAL STRUCTURE")

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.hist(within, bins=40)
plt.title("Within-cluster coherence")

plt.subplot(1,2,2)
plt.hist(between, bins=40)
plt.title("Between-cluster coherence")

plt.tight_layout()
plt.show()

# -------------------------------
# PROJECTION VIEW
# -------------------------------

projection = [np.trace(T[i] @ T[i]) for i in range(N)]

plt.figure(figsize=(8,3))
for k in range(CLUSTERS):
    idx = np.where(labels == k)[0]
    plt.scatter(idx, np.array(projection)[idx], label=f"C{k}")

plt.title("Cluster structure")
plt.legend()
plt.show()