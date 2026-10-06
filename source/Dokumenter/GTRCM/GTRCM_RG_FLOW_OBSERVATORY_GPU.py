# ============================================================
# FILE: GTRCM_RG_FLOW_OBSERVATORY_GPU.py
# ============================================================

import os
os.environ["XLA_PYTHON_CLIENT_PREALLOCATE"] = "false"
os.environ["XLA_PYTHON_CLIENT_MEM_FRACTION"] = "0.70"
os.environ["JAX_ENABLE_X64"] = "False"

import jax
import jax.numpy as jnp
import numpy as np
import matplotlib.pyplot as plt

from functools import partial

# ============================================================
# DEVICE INFO
# ============================================================

print("\n======================================")
print("GTRCM RG FLOW OBSERVATORY")
print("======================================")
print(jax.devices())
print("======================================\n")

# ============================================================
# GRID
# ============================================================

N = 192
DX = 0.25
DT = 0.002

STEPS = 6000
RG_INTERVAL = 200

SNAPSHOT_INTERVAL = 400

EPS = 1e-8

# ============================================================
# PARAMETERS
# ============================================================

MU = 1.2
G4 = 1.0
G6 = 1.0

AX = 1.0
AY = 1.0

# ============================================================
# COORDINATES
# ============================================================

x = jnp.linspace(-12, 12, N, dtype=jnp.float32)
y = jnp.linspace(-12, 12, N, dtype=jnp.float32)

X, Y = jnp.meshgrid(x, y)

R2 = X**2 + Y**2

# ============================================================
# INITIAL FIELD
# ============================================================

key = jax.random.PRNGKey(0)

seed = (
    jnp.exp(-R2 / 6.0)
    * jnp.cos(2.0 * X)
)

seed += 0.10 * jax.random.normal(
    key,
    shape=(N, N),
    dtype=jnp.float32
)

seed /= (
    jnp.max(jnp.abs(seed)) + EPS
)

# ============================================================
# LAPLACIAN
# ============================================================

def laplacian(phi):

    xp = jnp.roll(phi, 1, axis=1)
    xm = jnp.roll(phi,-1, axis=1)

    yp = jnp.roll(phi, 1, axis=0)
    ym = jnp.roll(phi,-1, axis=0)

    dxx = AX * (xp - 2*phi + xm) / DX**2
    dyy = AY * (yp - 2*phi + ym) / DX**2

    return dxx + dyy

# ============================================================
# RG STEP
# ============================================================

def rg_step(phi):

    pooled = (
        phi[0::2,0::2]
        + phi[1::2,0::2]
        + phi[0::2,1::2]
        + phi[1::2,1::2]
    ) / 4.0

    up = jnp.repeat(
        jnp.repeat(pooled, 2, axis=0),
        2,
        axis=1
    )

    up = up[:N,:N]

    up /= (
        jnp.max(jnp.abs(up)) + EPS
    )

    return up

# ============================================================
# OBSERVABLES
# ============================================================

def coherence(phi):

    gx = jnp.mean(
        jnp.abs(phi - jnp.roll(phi,1,axis=1))
    )

    gy = jnp.mean(
        jnp.abs(phi - jnp.roll(phi,1,axis=0))
    )

    grad = gx + gy

    return 1.0 / (1.0 + grad)

def spectral_entropy(phi):

    fk = jnp.abs(jnp.fft.fft2(phi))**2

    pk = fk / (jnp.sum(fk) + EPS)

    return -jnp.sum(
        pk * jnp.log(pk + EPS)
    )

def anisotropy(phi):

    gx = jnp.mean(
        jnp.abs(phi - jnp.roll(phi,1,axis=1))
    )

    gy = jnp.mean(
        jnp.abs(phi - jnp.roll(phi,1,axis=0))
    )

    return jnp.abs(gx - gy) / (gx + gy + EPS)

def boundedness(phi):

    return 1.0 / (
        1.0 + jnp.max(jnp.abs(phi))
    )

def persistence_metric(
    coh,
    entropy,
    aniso,
    bound
):

    return (
        coh
        * bound
        * (1.0 - aniso)
    ) / (1.0 + entropy)

def spectral_radius(phi):

    fk = jnp.abs(jnp.fft.fft2(phi))

    return jnp.max(fk)

def attractor_drift(phi1, phi2):

    return jnp.mean(
        jnp.abs(phi1 - phi2)
    )

# ============================================================
# DYNAMICS STEP
# ============================================================

def evolve(phi, t):

    lap = laplacian(phi)

    nonlinear = (
        MU * phi
        - G4 * phi**3
        + G6 * phi**5
    )

    phi = phi + DT * (
        lap + nonlinear
    )

    phi = jnp.clip(phi, -10.0, 10.0)

    phi = jax.lax.cond(
        (t % RG_INTERVAL) == 0,
        lambda x: rg_step(x),
        lambda x: x,
        phi
    )

    return phi

# ============================================================
# STORAGE
# ============================================================

snapshots = []

coherence_history = []
entropy_history = []
anisotropy_history = []
omega_history = []
spectral_history = []
drift_history = []

# ============================================================
# MAIN LOOP
# ============================================================

phi = seed

previous_phi = phi

for t in range(STEPS):

    phi = evolve(phi, t)

    if t % SNAPSHOT_INTERVAL == 0:

        coh = float(coherence(phi))
        ent = float(spectral_entropy(phi))
        aniso = float(anisotropy(phi))
        bound = float(boundedness(phi))
        omega = float(
            persistence_metric(
                coh,
                ent,
                aniso,
                bound
            )
        )

        spec = float(
            spectral_radius(phi)
        )

        drift = float(
            attractor_drift(
                phi,
                previous_phi
            )
        )

        coherence_history.append(coh)
        entropy_history.append(ent)
        anisotropy_history.append(aniso)
        omega_history.append(omega)
        spectral_history.append(spec)
        drift_history.append(drift)

        snapshots.append(
            np.array(phi)
        )

        previous_phi = phi

        print(
            f"step={t} | "
            f"Ω={omega:.6f} | "
            f"C={coh:.6f} | "
            f"S={ent:.6f} | "
            f"A={aniso:.6f} | "
            f"D={drift:.6f}"
        )

# ============================================================
# FINAL STATE
# ============================================================

phi_final = np.array(phi)

# ============================================================
# FOURIER SPECTRUM
# ============================================================

fk = np.abs(
    np.fft.fftshift(
        np.fft.fft2(phi_final)
    )
)

# ============================================================
# FLOW TRAJECTORY
# ============================================================

flow_x = np.array(coherence_history)
flow_y = np.array(entropy_history)

# ============================================================
# FINAL REPORT
# ============================================================

print("\n======================================")
print("FINAL RG FLOW REPORT")
print("======================================")

print(f"Final coherence     : {flow_x[-1]:.6f}")
print(f"Final entropy       : {flow_y[-1]:.6f}")
print(f"Final anisotropy    : {anisotropy_history[-1]:.6f}")
print(f"Final Ω             : {omega_history[-1]:.6f}")
print(f"Final drift         : {drift_history[-1]:.6f}")

print("======================================\n")

# ============================================================
# RG SNAPSHOTS
# ============================================================

num_snaps = len(snapshots)

cols = 4
rows = int(np.ceil(num_snaps / cols))

plt.figure(figsize=(16, 4*rows))

for i, snap in enumerate(snapshots):

    plt.subplot(rows, cols, i+1)

    plt.imshow(
        snap,
        cmap="inferno"
    )

    plt.title(
        f"RG Snapshot {i}"
    )

    plt.axis("off")

plt.tight_layout()

# ============================================================
# FLOW OBSERVABLES
# ============================================================

plt.figure(figsize=(14,10))

plt.subplot(2,3,1)

plt.plot(coherence_history)

plt.title("Coherence Flow")

plt.xlabel("Snapshot")
plt.ylabel("Coherence")

plt.subplot(2,3,2)

plt.plot(entropy_history)

plt.title("Spectral Entropy")

plt.xlabel("Snapshot")
plt.ylabel("Entropy")

plt.subplot(2,3,3)

plt.plot(anisotropy_history)

plt.title("Anisotropy")

plt.xlabel("Snapshot")
plt.ylabel("Anisotropy")

plt.subplot(2,3,4)

plt.plot(omega_history)

plt.title("Persistence Metric Ω")

plt.xlabel("Snapshot")
plt.ylabel("Ω")

plt.subplot(2,3,5)

plt.plot(spectral_history)

plt.title("Spectral Radius")

plt.xlabel("Snapshot")
plt.ylabel("Radius")

plt.subplot(2,3,6)

plt.plot(drift_history)

plt.title("Attractor Drift")

plt.xlabel("Snapshot")
plt.ylabel("Drift")

plt.tight_layout()

# ============================================================
# FLOW GEOMETRY
# ============================================================

plt.figure(figsize=(8,8))

plt.plot(
    flow_x,
    flow_y,
    marker="o"
)

plt.xlabel("Coherence")
plt.ylabel("Entropy")

plt.title(
    "RG Flow Trajectory in Persistence Space"
)

# ============================================================
# FINAL FIELD + SPECTRUM
# ============================================================

plt.figure(figsize=(14,6))

plt.subplot(1,2,1)

plt.imshow(
    phi_final,
    cmap="inferno"
)

plt.title(
    "Final Persistence Field"
)

plt.colorbar()

plt.subplot(1,2,2)

plt.imshow(
    np.log(fk + EPS),
    cmap="viridis"
)

plt.title(
    "Fourier Spectrum"
)

plt.colorbar()

plt.tight_layout()

# ============================================================
# ATTRACTOR PHASE SPACE
# ============================================================

plt.figure(figsize=(8,8))

plt.scatter(
    anisotropy_history,
    omega_history,
    c=coherence_history,
    s=100
)

plt.xlabel("Anisotropy")
plt.ylabel("Ω")

plt.title(
    "Attractor Persistence Geometry"
)

plt.colorbar(label="Coherence")

# ============================================================
# SHOW
# ============================================================

plt.show()
