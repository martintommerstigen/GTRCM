# ============================================================
# GTRCM_THETA_ANALYSIS_VONMISES.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i0
from scipy.optimize import minimize

np.random.seed(42)

# ------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------

N = 60
DIM = 2
STEPS = 150
THERMALIZATION = 100

NOISE = 0.02

# ------------------------------------------------------------
# STATE INIT
# ------------------------------------------------------------

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ------------------------------------------------------------
# SIMPLE DYNAMICS
# ------------------------------------------------------------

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

        total += NOISE * (np.random.randn(DIM) + 1j * np.random.randn(DIM))
        new_states[i] = total

    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states

# ------------------------------------------------------------
# COLLECT THETA
# ------------------------------------------------------------

def collect_theta_samples(states):
    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            thetas.append(np.angle(overlap))

    return np.array(thetas)

# ------------------------------------------------------------
# VON MISES FIT
# ------------------------------------------------------------

def von_mises_pdf(theta, kappa):
    return np.exp(kappa * np.cos(theta)) / (2 * np.pi * i0(kappa))

def fit_von_mises(thetas):

    def neg_log_likelihood(kappa):
        if kappa < 0:
            return 1e10
        pdf = von_mises_pdf(thetas, kappa)
        return -np.sum(np.log(pdf + 1e-12))

    res = minimize(neg_log_likelihood, x0=[1.0], bounds=[(0, 50)])
    return res.x[0]

# ------------------------------------------------------------
# COUPLINGS
# ------------------------------------------------------------

def compute_coupling_ratio(states):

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

    g = den / count
    g_prime = num / count

    return g_prime / g, g, g_prime

# ------------------------------------------------------------
# ANALYTICAL RATIO (KEY RESULT)
# ------------------------------------------------------------

def analytical_ratio(kappa):
    """
    Approximation:
    g'/g ≈ sqrt(1 - (I1/I0)^2) / (I1/I0)
    """
    from scipy.special import i1

    R = i1(kappa) / i0(kappa)

    return np.sqrt(1 - R**2) / (R + 1e-8)

# ------------------------------------------------------------
# PLOT
# ------------------------------------------------------------

def plot_distribution(thetas, kappa):

    plt.figure()

    plt.hist(thetas, bins=100, density=True, alpha=0.6, label="Data")

    x = np.linspace(-np.pi, np.pi, 500)
    y = von_mises_pdf(x, kappa)

    plt.plot(x, y, label=f"von Mises (kappa={kappa:.2f})")

    plt.legend()
    plt.title("Phase Distribution P(theta)")
    plt.grid()

    plt.show()

# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__ == "__main__":

    print("Thermalizing...")

    for _ in range(THERMALIZATION):
        states = evolve(states)

    thetas = collect_theta_samples(states)

    print("Fitting von Mises...")

    kappa = fit_von_mises(thetas)

    ratio_num, g, gp = compute_coupling_ratio(states)
    ratio_analytical = analytical_ratio(kappa)

    print("\n---- RESULTS ----")
    print(f"kappa (fit)     = {kappa:.4f}")
    print(f"g'/g (numeric)  = {ratio_num:.4f}")
    print(f"g'/g (analytic) = {ratio_analytical:.4f}")

    plot_distribution(thetas, kappa)