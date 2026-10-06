# ============================================================
# FILE: GTRCM_GPU_PHASE_SWEEP.py
# ============================================================

import jax
import jax.numpy as jnp
import numpy as np
import matplotlib.pyplot as plt
from functools import partial

# ============================================================
# GPU INFO
# ============================================================

print("\n======================================")
print("JAX devices:")
print(jax.devices())
print("======================================\n")

# ============================================================
# GRID
# ============================================================

N = 128
STEPS = 2000
DT = 0.01
DX = 1.0

RG_INTERVAL = 100

# ============================================================
# PARAMETER SWEEP
# ============================================================

AY_VALUES = jnp.linspace(0.1, 1.0, 24)

AX = 1.0
MU = 0.9
G = 1.0

EPS = 1e-8

# ============================================================
# INITIAL FIELD
# ============================================================

x = jnp.linspace(-1, 1, N)
y = jnp.linspace(-1, 1, N)

X, Y = jnp.meshgrid(x, y)

seed = (
    jnp.exp(-40*((X-0.15)**2 + Y**2))
    - jnp.exp(-40*((X+0.15)**2 + Y**2))
)

# ============================================================
# LAPLACIAN
# ============================================================

def laplacian(phi, ax, ay):

    xp = jnp.roll(phi,  1, axis=1)
    xm = jnp.roll(phi, -1, axis=1)

    yp = jnp.roll(phi,  1, axis=0)
    ym = jnp.roll(phi, -1, axis=0)

    dxx = ax * (xp - 2*phi + xm) / DX**2
    dyy = ay * (yp - 2*phi + ym) / DX**2

    return dxx + dyy

# ============================================================
# RG COARSE GRAIN
# ============================================================

def rg_step(phi):

    pooled = (
        phi[0::2,0::2]
        + phi[1::2,0::2]
        + phi[0::2,1::2]
        + phi[1::2,1::2]
    ) / 4.0

    up = jnp.repeat(jnp.repeat(pooled, 2, axis=0), 2, axis=1)

    up = up[:N,:N]

    up = up / (jnp.max(jnp.abs(up)) + EPS)

    return up

# ============================================================
# OBSERVABLES
# ============================================================

def coherence(phi):

    gx = jnp.mean(jnp.abs(phi - jnp.roll(phi,1,axis=1)))
    gy = jnp.mean(jnp.abs(phi - jnp.roll(phi,1,axis=0)))

    return 1.0 / (EPS + gx + gy)

def anisotropy(phi):

    gx = jnp.mean(jnp.abs(phi - jnp.roll(phi,1,axis=1)))
    gy = jnp.mean(jnp.abs(phi - jnp.roll(phi,1,axis=0)))

    return jnp.abs(gx - gy) / (gx + gy + EPS)

def spectral_entropy(phi):

    fk = jnp.abs(jnp.fft.fft2(phi))**2
    pk = fk / (jnp.sum(fk) + EPS)

    return -jnp.sum(pk * jnp.log(pk + EPS))

def bounded_stability(phi_old, phi_new):

    delta = jnp.mean(jnp.abs(phi_old - phi_new))

    return jnp.exp(-10.0 * delta)

# ============================================================
# SINGLE EVOLUTION
# ============================================================

@partial(jax.jit, static_argnums=(0,))
def run_system(dummy, ay):

    phi = seed

    coh_hist = []
    ent_hist = []
    aniso_hist = []
    omega_hist = []

    old_phi = phi

    for t in range(STEPS):

        lap = laplacian(phi, AX, ay)

        nonlinear = (
            MU * phi
            - G * phi**3
        )

        phi = phi + DT * (lap + nonlinear)

        phi = phi / (jnp.max(jnp.abs(phi)) + EPS)

        if t % RG_INTERVAL == 0:
            phi = rg_step(phi)

        if t % 50 == 0:

            coh = coherence(phi)
            ent = spectral_entropy(phi)
            aniso = anisotropy(phi)
            stab = bounded_stability(old_phi, phi)

            omega = (
                coh * stab
            ) / (1.0 + ent)

            coh_hist.append(coh)
            ent_hist.append(ent)
            aniso_hist.append(aniso)
            omega_hist.append(omega)

            old_phi = phi

    final_coh = coh_hist[-1]
    final_ent = ent_hist[-1]
    final_aniso = aniso_hist[-1]
    final_omega = omega_hist[-1]

    return jnp.array([
        ay,
        final_coh,
        final_ent,
        final_aniso,
        final_omega
    ])

# ============================================================
# VMAP GPU SWEEP
# ============================================================

batched_run = jax.vmap(
    partial(run_system, 0),
    in_axes=(0,)
)

results = batched_run(AY_VALUES)

results = np.array(results)

# ============================================================
# RESULTS
# ============================================================

ay_vals = results[:,0]
coh_vals = results[:,1]
ent_vals = results[:,2]
aniso_vals = results[:,3]
omega_vals = results[:,4]

# ============================================================
# REGIME CLASSIFICATION
# ============================================================

labels = []

for a in aniso_vals:

    if a < 0.05:
        labels.append("ISOTROPIC")

    elif a < 0.20:
        labels.append("WEAK ANISOTROPY")

    else:
        labels.append("ANISOTROPIC")

# ============================================================
# PRINT
# ============================================================

print("\n======================================")
print("FINAL PHASE CLASSIFICATION")
print("======================================")

for i in range(len(ay_vals)):

    print(
        f"AY={ay_vals[i]:.3f} | "
        f"A={aniso_vals[i]:.4f} | "
        f"Ω={omega_vals[i]:.4f} | "
        f"{labels[i]}"
    )

# ============================================================
# PLOTS
# ============================================================

plt.figure(figsize=(14,10))

plt.subplot(2,2,1)
plt.plot(ay_vals, aniso_vals)
plt.xlabel("AY")
plt.ylabel("Final anisotropy")
plt.title("Anisotropy RG Flow")

plt.subplot(2,2,2)
plt.plot(ay_vals, coh_vals)
plt.xlabel("AY")
plt.ylabel("Coherence")
plt.title("Persistence Coherence")

plt.subplot(2,2,3)
plt.plot(ay_vals, ent_vals)
plt.xlabel("AY")
plt.ylabel("Spectral entropy")
plt.title("Entropy Structure")

plt.subplot(2,2,4)
plt.plot(ay_vals, omega_vals)
plt.xlabel("AY")
plt.ylabel("Ω")
plt.title("Persistence Metric")

plt.tight_layout()
plt.show()

# ============================================================
# PHASE MAP
# ============================================================

phase_map = np.zeros((1, len(labels)))

for i, lab in enumerate(labels):

    if lab == "ISOTROPIC":
        phase_map[0,i] = 0

    elif lab == "WEAK ANISOTROPY":
        phase_map[0,i] = 1

    else:
        phase_map[0,i] = 2

plt.figure(figsize=(12,2))

plt.imshow(
    phase_map,
    aspect="auto"
)

plt.yticks([])
plt.xticks(
    np.arange(len(ay_vals)),
    [f"{v:.2f}" for v in ay_vals],
    rotation=90
)

plt.title("Persistence Phase Diagram")
plt.xlabel("AY")

plt.colorbar(label="0=Iso,1=Weak,2=Aniso")

plt.tight_layout()
plt.show()
