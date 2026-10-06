# compare_force_fixed.py

import numpy as cp
import cupy as cp
import matplotlib.pyplot as plt
from scipy.ndimage import maximum_filter

# =========================
# PARAMETERS
# =========================
N = 512
L = 10.0
dx = L / N
dt = 0.01
steps = 1500
nu = 1e-3

# =========================
# GRID
# =========================
x = cp.linspace(-L/2, L/2, N)
X, Y = cp.meshgrid(x, x)

X_cpu = cp.asnumpy(X)
Y_cpu = cp.asnumpy(Y)

kx = cp.fft.fftfreq(N, d=dx) * 2 * cp.pi
KX, KY = cp.meshgrid(kx, kx)
k2 = KX**2 + KY**2

# =========================
# INITIAL CONDITION
# =========================
def init_two_blobs(d):
    sigma = 0.5
    P = cp.exp(-((X + d/2)**2 + Y**2)/sigma**2)
    P += cp.exp(-((X - d/2)**2 + Y**2)/sigma**2)
    return P

# =========================
# FOURIER KERNEL
# =========================
def kernel_hat():
    sigma = 2.0
    k0 = 3.0
    return cp.exp(-k2 / sigma**2) * cp.cos(cp.sqrt(k2) / k0)

K_hat = kernel_hat()

# =========================
# REAL KERNEL VIA IFFT
# =========================
K_real_grid = cp.real(cp.fft.ifft2(K_hat))
K_real_grid = cp.fft.fftshift(K_real_grid)
K_real_cpu = cp.asnumpy(K_real_grid)

# radial coordinate
r_grid = np.sqrt(X_cpu**2 + Y_cpu**2)

# radial average → K(r)
def radial_profile(field, r):
    bins = np.linspace(0, L/2, 200)
    digitized = np.digitize(r.flatten(), bins)

    prof = np.array([
        field.flatten()[digitized == i].mean()
        for i in range(1, len(bins))
    ])
    r_mid = 0.5 * (bins[:-1] + bins[1:])
    return r_mid, prof

r_vals, K_vals = radial_profile(K_real_cpu, r_grid)

# derivative
dK = np.gradient(K_vals, r_vals)

def K_prime_interp(r):
    return np.interp(r, r_vals, dK, left=0, right=0)

# =========================
# RESPONSE
# =========================
def f(S):
    return S - S**3

# =========================
# PEAK DETECTION (FIXED)
# =========================
def get_peaks(P):
    P_cpu = cp.asnumpy(P)

    neighborhood = maximum_filter(P_cpu, size=10)
    peaks = (P_cpu == neighborhood)

    coords = np.argwhere(peaks)
    values = P_cpu[peaks]

    if len(values) < 2:
        return None

    idx = np.argsort(values)[-2:]
    return coords[idx]

# =========================
# SIMULATION
# =========================
def run_sim(d0):
    P = init_two_blobs(d0)
    d_hist = []

    for t in range(steps):
        P_hat = cp.fft.fft2(P)

        S = cp.real(cp.fft.ifft2(K_hat * P_hat))
        lap4 = cp.real(cp.fft.ifft2(k2**2 * P_hat))

        P = P * (1 + dt * f(S - nu * lap4))
        P = cp.maximum(P, 0)

        if t % 10 == 0:
            peaks = get_peaks(P)
            if peaks is None or len(peaks) < 2:
                break

            (y1, x1), (y2, x2) = peaks
            dx_ = X_cpu[y1, x1] - X_cpu[y2, x2]
            dy_ = Y_cpu[y1, x1] - Y_cpu[y2, x2]
            d = np.sqrt(dx_**2 + dy_**2)

            d_hist.append(d)

    return np.array(d_hist)

# =========================
# THEORY FORCE
# =========================
def F_theory(d, R, A=1.0):
    thetas = np.linspace(0, 2*np.pi, 400)

    r = np.sqrt(d**2 + R**2 - 2*d*R*np.cos(thetas))
    integrand = K_prime_interp(r) * (d - R*np.cos(thetas)) / r

    return -A * R * np.trapz(integrand, thetas)

# =========================
# RUN
# =========================
d0 = 4.0
d_hist = run_sim(d0)

t = np.arange(len(d_hist)) * dt * 10
v = np.gradient(d_hist, t)

# =========================
# ESTIMATE R
# =========================
R_est = np.mean(d_hist[-50:]) / 2

# =========================
# THEORY CURVE
# =========================
d_vals = np.linspace(min(d_hist), max(d_hist), 120)
F_vals = np.array([F_theory(d, R_est) for d in d_vals])

# normalize (shape-only comparison)
scale = np.max(np.abs(v)) / np.max(np.abs(F_vals))
F_vals *= scale

# =========================
# PLOT
# =========================
plt.figure(figsize=(6,5))
plt.plot(d_hist, v, '.', label="Simulation")
plt.plot(d_vals, F_vals, '-', label="Theory")
plt.xlabel("d")
plt.ylabel("dd/dt")
plt.title("Theory vs simulation")
plt.legend()
plt.grid()
plt.show()
