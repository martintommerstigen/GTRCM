# ============================================================
# GTRCM_BASELINE_SHIFT_THEORY.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

EPS = 0.05
ALIGN_VALUES = np.linspace(0.0, 1.0, 20)

# ============================================================
# LOAD / DEFINE BASELINE
# ============================================================

# 👉 erstatt med dine data fra align = 0
theta0 = np.load("theta0.npy")
r0 = np.load("r0.npy")


# ============================================================
# SELF-CONSISTENT SHIFT
# ============================================================

def solve_delta(theta, r, align):

    def update_delta(delta):
        return EPS * align * np.mean(r * np.sin(theta - delta))

    delta = 0.0

    for _ in range(200):
        new_delta = update_delta(delta)
        if abs(new_delta - delta) < 1e-8:
            break
        delta = new_delta

    return delta


# ============================================================
# COMPUTE RATIO
# ============================================================

def compute_ratio(theta, r, delta):

    theta_eff = theta - delta

    num = np.mean(np.abs(r * np.sin(theta_eff)))
    den = np.mean(np.abs(r * np.cos(theta_eff)))

    return num / den


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    ratios = []

    for align in ALIGN_VALUES:

        delta = solve_delta(theta0, r0, align)
        g = compute_ratio(theta0, r0, delta)

        print(f"align={align:.3f} → g'/g={g:.3f}, delta={delta:.4f}")

        ratios.append(g)

    plt.figure()
    plt.plot(ALIGN_VALUES, ratios, 'o-')
    plt.xlabel("Alignment")
    plt.ylabel("g'/g (theory from P0)")
    plt.title("Baseline-shift Theory")
    plt.grid()
    plt.show()