# ============================================================
# GTRCM_THETA_ANALYSIS_FULL.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# ------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------

np.random.seed(42)

N = 60
DIM = 2
STEPS = 150
THERMALIZATION = 100

NOISE = 0.02
COUPLING = 0.1

# ------------------------------------------------------------
# STATE INIT
# ------------------------------------------------------------

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ------------------------------------------------------------
# SIMPLE RELATIONAL DYNAMICS (placeholder)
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

        # noise
        total += NOISE * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    # normalize
    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states

# ------------------------------------------------------------
# COLLECT THETA
# ------------------------------------------------------------

def collect_theta_samples(states):
    N = len(states)
    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            thetas.append(theta)

    return np.array(thetas)

# ------------------------------------------------------------
# ANALYSIS
# ------------------------------------------------------------

def analyze_theta_distribution(thetas, bins=100):

    mu, sigma = norm.fit(thetas)

    hist, bin_edges = np.histogram(thetas, bins=bins, density=True)
    centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])

    return {
        "mu": mu,
        "sigma": sigma,
        "hist": hist,
        "centers": centers
    }

# ------------------------------------------------------------
# COUPLINGS (SYMMETRIC DEFINISJON)
# ------------------------------------------------------------

def compute_coupling_ratio(states):

    N = len(states)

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
# PLOT
# ------------------------------------------------------------

def plot_theta_distribution(thetas, fit_results):

    plt.figure()

    plt.hist(thetas, bins=100, density=True, alpha=0.6, label="Data")

    x = np.linspace(-np.pi, np.pi, 500)
    pdf = norm.pdf(x, fit_results["mu"], fit_results["sigma"])

    plt.plot(x, pdf, label="Gaussian fit")

    plt.title("Phase Distribution P(theta)")
    plt.xlabel("theta")
    plt.ylabel("density")
    plt.legend()
    plt.grid()

    try:
        plt.show()
    except:
        plt.savefig("theta_distribution.png")
        print("Plot saved to theta_distribution.png")

# ------------------------------------------------------------
# FULL PIPELINE
# ------------------------------------------------------------

def full_theta_analysis(states):

    thetas = collect_theta_samples(states)

    fit = analyze_theta_distribution(thetas)

    ratio, g, g_prime = compute_coupling_ratio(states)

    print("\n---- Theta Analysis ----")
    print(f"mu        = {fit['mu']:.6f}")
    print(f"sigma     = {fit['sigma']:.6f}")
    print(f"g'/g      = {ratio:.6f}")
    print(f"g         = {g:.6f}")
    print(f"g'        = {g_prime:.6f}")

    plot_theta_distribution(thetas, fit)

    return fit["sigma"], ratio

# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__ == "__main__":

    print("Thermalizing system...")

    for _ in range(THERMALIZATION):
        states = evolve(states)

    print("Sampling phase distribution...")

    sigma, ratio = full_theta_analysis(states)

    print("\nFINAL RESULT:")
    print(f"sigma = {sigma}")
    print(f"g'/g  = {ratio}")