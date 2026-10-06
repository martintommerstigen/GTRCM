# ============================================================
# FILE: GTRCM_CUBIC_QUINTIC_GPU_LANDSCAPE.py
# ============================================================

import os
os.environ["XLA_PYTHON_CLIENT_PREALLOCATE"] = "false"
os.environ["XLA_PYTHON_CLIENT_MEM_FRACTION"] = "0.50"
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
print("GTRCM CUBIC-QUINTIC GPU LANDSCAPE")
print("======================================")
print(jax.devices())
print("======================================\n")

# ============================================================
# GRID
# ============================================================

N = 192
DX = 0.25
DT = 0.002

STEPS = 5000
RG_INTERVAL = 200

EPS = 1e-8

# ============================================================
# PARAMETER SWEEP
# ============================================================

MU_VALUES = jnp.linspace(0.2, 2.0, 20)
G4_VALUES = jnp.linspace(0.2, 3.0, 20)

# quintic stabilization
G6 = 1.0

# isotropic propagation
AX = 1.0
AY = 1.0

# ============================================================
# GRID
# ============================================================

x = jnp.linspace(-12, 12, N, dtype=jnp.float32)
y = jnp.linspace(-12, 12, N, dtype=jnp.float32)

X, Y = jnp.meshgrid(x, y)

R2 = X**2 + Y**2

# ============================================================
# INITIAL FIELD
# ============================================================

seed = (
    jnp.exp(-R2 / 6.0)
    * jnp.cos(2.5 * X)
)

seed += 0.05 * jax.random.normal(
    jax.random.PRNGKey(0),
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
# RG COARSE GRAIN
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

# ============================================================
# SINGLE STEP
# ============================================================

def evolve_step(t, phi, mu, g4):

    lap = laplacian(phi)

    nonlinear = (
        mu * phi
        - g4 * phi**3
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
# DYNAMICS
# ============================================================

@partial(jax.jit, static_argnums=(0,))
def run_system(dummy, params):

    mu, g4 = params

    phi = seed

    def body(t, state):

        return evolve_step(
            t,
            state,
            mu,
            g4
        )

    phi = jax.lax.fori_loop(
        0,
        STEPS,
        body,
        phi
    )

    # ========================================================
    # FINAL OBSERVABLES
    # ========================================================

    coh = coherence(phi)

    entropy = spectral_entropy(phi)

    aniso = anisotropy(phi)

    bound = boundedness(phi)

    omega = persistence_metric(
        coh,
        entropy,
        aniso,
        bound
    )

    # ========================================================
    # ADAPTIVE REGIME CLASSIFICATION
    # ========================================================

    stable = (
        (bound > 0.08)
        &
        (entropy < 6.0)
    )

    condensed = (
        stable
        &
        (coh > 0.75)
        &
        (aniso < 0.03)
    )

    divergent = (
        bound < 0.03
    )

    return jnp.array([
        coh,
        entropy,
        aniso,
        bound,
        omega,
        stable.astype(jnp.float32),
        condensed.astype(jnp.float32),
        divergent.astype(jnp.float32)
    ])

# ============================================================
# BUILD PARAMETER GRID
# ============================================================

PARAMS = []

for mu in np.array(MU_VALUES):

    for g4 in np.array(G4_VALUES):

        PARAMS.append([mu, g4])

PARAMS = jnp.array(
    PARAMS,
    dtype=jnp.float32
)

# ============================================================
# GPU PARALLEL SWEEP
# ============================================================

batched_run = jax.vmap(
    partial(run_system, 0),
    in_axes=(0,)
)

# ============================================================
# BATCHED EXECUTION
# ============================================================

BATCH_SIZE = 8

all_results = []

for i in range(0, len(PARAMS), BATCH_SIZE):

    batch = PARAMS[i:i+BATCH_SIZE]

    print(
        f"Running batch "
        f"{i//BATCH_SIZE + 1} / "
        f"{int(np.ceil(len(PARAMS)/BATCH_SIZE))}"
    )

    r = batched_run(batch)

    all_results.append(
        np.array(r)
    )

results = np.concatenate(
    all_results,
    axis=0
)

# ============================================================
# RESHAPE RESULTS
# ============================================================

shape = (
    len(MU_VALUES),
    len(G4_VALUES)
)

COH = results[:,0].reshape(shape)
ENT = results[:,1].reshape(shape)
ANISO = results[:,2].reshape(shape)
BOUND = results[:,3].reshape(shape)
OMEGA = results[:,4].reshape(shape)

STABLE = results[:,5].reshape(shape)
CONDENSED = results[:,6].reshape(shape)
DIVERGENT = results[:,7].reshape(shape)

# ============================================================
# PRINT SUMMARY
# ============================================================

stable_fraction = np.mean(STABLE)
condensed_fraction = np.mean(CONDENSED)
divergent_fraction = np.mean(DIVERGENT)

print("\n======================================")
print("LANDSCAPE SUMMARY")
print("======================================")

print(f"Stable fraction     : {stable_fraction:.4f}")
print(f"Condensed fraction  : {condensed_fraction:.4f}")
print(f"Divergent fraction  : {divergent_fraction:.4f}")

print("======================================\n")

# ============================================================
# PLOTS
# ============================================================

extent = [
    float(G4_VALUES.min()),
    float(G4_VALUES.max()),
    float(MU_VALUES.min()),
    float(MU_VALUES.max())
]

plt.figure(figsize=(14,10))

plt.subplot(2,2,1)

plt.imshow(
    OMEGA,
    origin="lower",
    aspect="auto",
    extent=extent
)

plt.colorbar(label="Ω")

plt.xlabel("Quartic coupling g4")
plt.ylabel("Mass scale μ")

plt.title("Persistence Metric Ω")

plt.subplot(2,2,2)

plt.imshow(
    COH,
    origin="lower",
    aspect="auto",
    extent=extent
)

plt.colorbar(label="Coherence")

plt.xlabel("g4")
plt.ylabel("μ")

plt.title("Coherence Landscape")

plt.subplot(2,2,3)

plt.imshow(
    ENT,
    origin="lower",
    aspect="auto",
    extent=extent
)

plt.colorbar(label="Entropy")

plt.xlabel("g4")
plt.ylabel("μ")

plt.title("Spectral Entropy")

plt.subplot(2,2,4)

plt.imshow(
    ANISO,
    origin="lower",
    aspect="auto",
    extent=extent
)

plt.colorbar(label="Anisotropy")

plt.xlabel("g4")
plt.ylabel("μ")

plt.title("Residual Anisotropy")

plt.tight_layout()
plt.show()

# ============================================================
# PHASE DIAGRAM
# ============================================================

phase = np.zeros(shape)

phase += STABLE
phase += CONDENSED
phase += 2 * DIVERGENT

plt.figure(figsize=(10,8))

plt.imshow(
    phase,
    origin="lower",
    aspect="auto",
    extent=extent
)

plt.xlabel("Quartic coupling g4")
plt.ylabel("Mass scale μ")

plt.title(
    "GTRCM Cubic-Quintic Persistence Phase Diagram"
)

plt.colorbar(
    label=(
        "0=dead | "
        "1=stable | "
        "2=condensed | "
        "3=divergent"
    )
)

plt.tight_layout()
plt.show()
