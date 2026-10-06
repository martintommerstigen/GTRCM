import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2)

N = 64
STEPS = 200

# ============================================
# INIT (kompleks felt!)
# ============================================

def init_field():
    f = np.random.randn(N) + 1j*np.random.randn(N)
    return f / np.linalg.norm(f)

# ============================================
# NY DYNAMIKK (kritisk endring)
# ============================================

def evolve(f):

    new_f = f.copy()

    for i in range(N):
        interaction = 0j

        for j in range(N):
            if i == j:
                continue

            # 🔥 fase-basert kobling (ikke bare differanse)
            interaction += 1j * (f[j] - f[i])

        new_f[i] += 0.01 * interaction

    return new_f

# ============================================
# FOURIER
# ============================================

def project_modes(f):
    F = np.fft.fft(f)
    power = np.abs(F)**2
    return power / np.sum(power)

# ============================================
# RUN
# ============================================

f = init_field()

mode_history = []

for _ in range(STEPS):
    f = evolve(f)
    modes = project_modes(f)
    mode_history.append(modes)

mode_history = np.array(mode_history)

# ============================================
# PLOT
# ============================================

plt.imshow(mode_history.T, aspect='auto')
plt.colorbar(label="Mode Power")
plt.xlabel("Time")
plt.ylabel("Frequency Mode")
plt.title("Mode Stability (Wave Dynamics)")
plt.show()