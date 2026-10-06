import numpy as np
import matplotlib.pyplot as plt

np.random.seed(3)

N = 64
STEPS = 200

def init_field():
    f = np.random.randn(N) + 1j*np.random.randn(N)
    return f / np.linalg.norm(f)

def evolve(f):
    new_f = f.copy()

    for i in range(N):
        interaction = 0j

        for j in range(N):
            if i == j:
                continue

            interaction += 1j * (f[j] - f[i])

        new_f[i] += 0.01 * interaction

    return new_f

def get_phases(f):
    F = np.fft.fft(f)
    return np.angle(F)

f = init_field()

phase_history = []

for _ in range(STEPS):
    f = evolve(f)
    phase_history.append(get_phases(f))

phase_history = np.array(phase_history)

plt.imshow(phase_history.T, aspect='auto', cmap='twilight')
plt.colorbar(label="Phase")
plt.xlabel("Time")
plt.ylabel("Mode")
plt.title("Phase Evolution")
plt.show()