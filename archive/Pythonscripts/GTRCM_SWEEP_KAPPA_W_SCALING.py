# ============================================================
# GTRCM_SWEEP_KAPPA_W_SCALING.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i0
from scipy.optimize import curve_fit

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 120
THERM = 80

noise_vals = np.linspace(0.01, 0.08, 5)
align_vals = np.linspace(0.1, 1.0, 6)

EPS = 0.05

# ============================================================
# INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

# ============================================================
# EVOLUTION
# ============================================================

def evolve(states, noise, align_strength):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

        total = np.zeros(DIM, dtype=complex)

        alignment_accum = 0.0
        weight_accum = 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            r = np.abs(overlap)

            alignment_accum += r * np.sin(theta)
            weight_accum += r

        alignment_field = alignment_accum / weight_accum if weight_accum > 0 else 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)

            theta_eff = theta - EPS * align_strength * alignment_field
            phase = np.exp(1j * theta_eff)

            total += phase * states[j]

        total += noise * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states

# ============================================================
# OBSERVABLES
# ============================================================

def collect_theta(states):

    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            thetas.append(theta)

    return np.array(thetas)


def compute_ratio(states):

    num = 0.0
    den = 0.0
    count = 0

    for i in range(N):
        for j in range(i+1, N):

            overlap = np.vdot(states[i], states[j])

            r = np.abs(overlap)
            theta = np.angle(overlap)

            num += np.abs(r * np.sin(theta))
            den += np.abs(r * np.cos(theta))
            count += 1

    return (num / count) / (den / count)

# ============================================================
# BIMODAL FIT
# ============================================================

def bimodal_von_mises(theta, kappa, w):
    vm0 = np.exp(kappa * np.cos(theta)) / (2 * np.pi * i0(kappa))
    vm_pi = np.exp(-kappa * np.cos(theta)) / (2 * np.pi * i0(kappa))
    return (1 - w) * vm0 + w * vm_pi


def fit_bimodal(thetas):

    hist, bins = np.histogram(thetas, bins=100, density=True)
    centers = 0.5 * (bins[:-1] + bins[1:])

    try:
        popt, _ = curve_fit(
            bimodal_von_mises,
            centers,
            hist,
            p0=[5.0, 0.2],
            bounds=([0.1, 0.0], [50.0, 0.5]),
            maxfev=20000
        )
        return popt
    except:
        return None

# ============================================================
# MAIN SWEEP
# ============================================================

kappa_list = []
w_list = []
ratio_list = []

print("Running kappa-w sweep...")

for noise in noise_vals:
    for align in align_vals:

        states = np.array([random_state() for _ in range(N)])

        # thermalize
        for _ in range(THERM):
            states = evolve(states, noise, align)

        # sample
        for _ in range(STEPS):
            states = evolve(states, noise, align)

        thetas = collect_theta(states)
        fit = fit_bimodal(thetas)

        if fit is None:
            continue

        kappa, w = fit
        ratio = compute_ratio(states)

        kappa_list.append(kappa)
        w_list.append(w)
        ratio_list.append(ratio)

        print(f"noise={noise:.3f}, align={align:.3f} → kappa={kappa:.2f}, w={w:.2f}, g'/g={ratio:.3f}")

# ============================================================
# PLOTS
# ============================================================

kappa_arr = np.array(kappa_list)
w_arr = np.array(w_list)
ratio_arr = np.array(ratio_list)

# 3D scatter
fig = plt.figure()
ax = fig.add_subplot(projection='3d')

ax.scatter(kappa_arr, w_arr, ratio_arr)

ax.set_xlabel("kappa")
ax.set_ylabel("w")
ax.set_zlabel("g'/g")
ax.set_title("g'/g vs (kappa, w)")

plt.show()

# 2D colored projection
plt.figure()
sc = plt.scatter(kappa_arr, w_arr, c=ratio_arr)
plt.colorbar(sc, label="g'/g")
plt.xlabel("kappa")
plt.ylabel("w")
plt.title("Scaling structure")

plt.show()