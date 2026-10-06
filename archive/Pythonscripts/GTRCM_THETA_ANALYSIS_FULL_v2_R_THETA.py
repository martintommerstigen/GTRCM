# ============================================================
# GTRCM_THETA_ANALYSIS_FULL_v2_R_THETA.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i0
from scipy.optimize import minimize

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2

THERMALIZATION = 100
STEPS = 50

NOISE = 0.02

# ============================================================
# STATE INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# DYNAMICS
# ============================================================

def evolve(states):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

        total = np.zeros(DIM, dtype=complex)

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            phase = np.exp(1j * np.angle(overlap))

            total += phase * states[j]

        # noise
        total += NOISE * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    # normalize
    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states

# ============================================================
# DATA COLLECTION
# ============================================================

def collect_r_theta(states):

    r_vals = []
    theta_vals = []

    for i in range(N):
        for j in range(i+1, N):

            overlap = np.vdot(states[i], states[j])

            r = np.abs(overlap)
            theta = np.angle(overlap)

            r_vals.append(r)
            theta_vals.append(theta)

    return np.array(r_vals), np.array(theta_vals)

# ============================================================
# COUPLINGS
# ============================================================

def compute_couplings(r_vals, theta_vals):

    num = np.mean(np.abs(r_vals * np.sin(theta_vals)))
    den = np.mean(np.abs(r_vals * np.cos(theta_vals)))

    g = den
    g_prime = num

    return g_prime / g, g, g_prime

# ============================================================
# VON MISES FIT (θ only)
# ============================================================

def von_mises_pdf(theta, kappa):
    return np.exp(kappa * np.cos(theta)) / (2 * np.pi * i0(kappa))

def fit_von_mises(thetas):

    def nll(kappa):
        if kappa < 0:
            return 1e10
        pdf = von_mises_pdf(thetas, kappa)
        return -np.sum(np.log(pdf + 1e-12))

    res = minimize(nll, x0=[1.0], bounds=[(0, 50)])
    return res.x[0]

# ============================================================
# ANALYSIS PLOTS
# ============================================================

def plot_theta_distribution(theta_vals, kappa):

    plt.figure()

    plt.hist(theta_vals, bins=100, density=True, alpha=0.6, label="Data")

    x = np.linspace(-np.pi, np.pi, 500)
    y = von_mises_pdf(x, kappa)

    plt.plot(x, y, label=f"von Mises fit (kappa={kappa:.4f})")

    plt.title("Phase Distribution P(theta)")
    plt.xlabel("theta")
    plt.ylabel("density")
    plt.legend()
    plt.grid()

    plt.show()

# ------------------------------------------------------------

def plot_r_theta_scatter(r_vals, theta_vals):

    plt.figure()

    plt.scatter(theta_vals, r_vals, s=5, alpha=0.1)

    plt.xlabel("theta")
    plt.ylabel("r = |<psi_i|psi_j>|")
    plt.title("Joint structure P(r, theta)")

    plt.grid()
    plt.show()

# ------------------------------------------------------------

def plot_conditional_r(theta_vals, r_vals):

    bins = np.linspace(-np.pi, np.pi, 50)
    digitized = np.digitize(theta_vals, bins)

    theta_centers = []
    r_mean = []

    for i in range(1, len(bins)):
        mask = digitized == i
        if np.sum(mask) > 10:
            theta_centers.append((bins[i] + bins[i-1]) / 2)
            r_mean.append(np.mean(r_vals[mask]))

    plt.figure()

    plt.plot(theta_centers, r_mean, marker='o')

    plt.xlabel("theta")
    plt.ylabel("<r | theta>")
    plt.title("Conditional expectation <r | theta>")

    plt.grid()
    plt.show()

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print("Thermalizing system...")

    for _ in range(THERMALIZATION):
        states = evolve(states)

    print("Sampling...")

    for _ in range(STEPS):
        states = evolve(states)

    # collect data
    r_vals, theta_vals = collect_r_theta(states)

    # couplings
    ratio, g, gp = compute_couplings(r_vals, theta_vals)

    # von Mises fit
    kappa = fit_von_mises(theta_vals)

    print("\n---- RESULTS ----")
    print(f"kappa (theta only) = {kappa:.6f}")
    print(f"g'/g               = {ratio:.6f}")
    print(f"g                  = {g:.6f}")
    print(f"g'                 = {gp:.6f}")

    # plots
    plot_theta_distribution(theta_vals, kappa)
    plot_r_theta_scatter(r_vals, theta_vals)
    plot_conditional_r(theta_vals, r_vals)