import numpy as np
import matplotlib.pyplot as plt

N = 64
STEPS = 200

def init_two_sources():
    f = np.zeros(N, dtype=complex)

    # to lokale "kilder"
    f[20] = 1.0
    f[44] = 1.0

    return f / np.linalg.norm(f)

def evolve(f):
    new_f = f.copy()

    for i in range(N):
        interaction = 0j

        neighbors = [(i-1) % N, (i+1) % N]

        for j in neighbors:
            interaction += 1j * (f[j] - f[i])

        new_f[i] += 0.05 * interaction

    new_f = new_f / np.linalg.norm(new_f)
    return new_f

def measure(f):
    return np.abs(f)**2

f = init_two_sources()

results = []

for _ in range(STEPS):
    f = evolve(f)
    results.append(measure(f))

results = np.array(results)

plt.imshow(results.T, aspect='auto')
plt.colorbar(label="Probability")
plt.xlabel("Time")
plt.ylabel("Position")
plt.title("Double Source Interference")
plt.show()