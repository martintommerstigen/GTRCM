# ============================================================
# FILE: GTRCM_ISOTROPY_ATTRACTOR_TEST.py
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
print("GTRCM ISOTROPY ATTRACTOR TEST")
print("======================================")
print(jax.devices())
print("======================================\n")

# ============================================================
# GRID
# ============================================================

N = 256
DX = 0.2
DT = 0.0015

STEPS = 6000

EPS = 1e-8

# ============================================================
# PARAMETER SWEEP
# ============================================================

AY_VALUES = jnp.linspace(0.5, 1.5, 32)

AX = 1.0

MU = 1.0
G4 = 1.5
G6 = 0.7

# ============================================================
# GRID
# ============================================================

x = jnp.linspace(-15, 15, N)
y = jnp.linspace(-15, 15, N)

X, Y = jnp.meshgrid(x, y)

R2 = X**2 + Y**2

# ============================================================
# ISOTROPIC INITIAL CONDITION
# ============================================================

key = jax.random.PRNGKey(42)

noise = 0.01 * jax.random.normal(key, (N, N))

seed = (
    jnp.exp(-R2 / 10.0)
    + noise
)

seed /= jnp.max(jnp.abs(seed))

# ============================================================
# LAPLACIAN
# ============================================================

def laplacian(phi, ax, ay):

    xp = jnp.roll(phi, 1, axis=1)
    xm = jnp.roll(phi,-1, axis=1)

    yp = jnp.roll(phi, 1, axis=0)
    ym = jnp.roll(phi,-1, axis=0)

    dxx = ax * (xp - 2*phi + xm) / DX**2
    dyy = ay * (yp - 2*phi + ym) / DX**2

    return dxx + dyy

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

    return 1.0 / (EPS + gx + gy)

def spectral_entropy(phi):

    fk = jnp.abs(jnp.fft.fft2(phi))**2

    pk = fk / (jnp.sum(fk) + EPS)

    return -jnp.sum(
        pk * jnp.log(pk + EPS)
    )

# ============================================================
# ROTATION-INVARIANT SPECTRAL ANISOTROPY
# ============================================================

kx = jnp.fft.fftfreq(N, d=DX) * 2*jnp.pi
ky = jnp.fft.fftfreq(N, d=DX) * 2*jnp.pi

KX, KY = jnp.meshgrid(kx, ky)

K2 = KX**2 + KY**2

def spectral_anisotropy(phi):

    fk = jnp.abs(jnp.fft.fft2(phi))**2

    numerator = jnp.sum(
        jnp.abs(KX**2 - KY**2) * fk
    )

    denominator = jnp.sum(
        (K2 + EPS) * fk
    )

    return numerator / (denominator + EPS)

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
# DYNAMICS
# ============================================================

@partial(jax.jit, static_argnums=(0,))
def run_system(dummy, ay):

    phi = seed

    coh_hist = []
    aniso_hist = []
    entropy_hist = []

    snapshots = []

    for t in range(STEPS):

        lap = laplacian(phi, AX, ay)

        nonlinear = (
            MU * phi
            - G4 * phi**3
            + G6 * phi**5
        )

        phi = phi + DT * (
            lap + nonlinear
        )

        phi = jnp.clip(phi, -10.0, 10.0)

        phi /= (
            jnp.max(jnp.abs(phi)) + EPS
        )

        if t % 200 == 0:

            coh = coherence(phi)

            entropy = spectral_entropy(phi)

            aniso = spectral_anisotropy(phi)

            coh_hist.append(coh)
            entropy_hist.append(entropy)
            aniso_hist.append(aniso)

        if t in [0, 1000, 3000, 5999]:
            snapshots.append(phi)

    final_coh = coh_hist[-1]
    final_entropy = entropy_hist[-1]
    final_aniso = aniso_hist[-1]

    bound = boundedness(phi)

    omega = persistence_metric(
        final_coh,
        final_entropy,
        final_aniso,
        bound
    )

    return (
        final_coh,
        final_entropy,
        final_aniso,
        omega,
        snapshots[-1]
    )

# ============================================================
# GPU SWEEP
# ============================================================

results = []

for ay in AY_VALUES:

    result = run_system(0, ay)

    results.append(result)

# ============================================================
# EXTRACT RESULTS
# ============================================================

coh_vals = []
entropy_vals = []
aniso_vals = []
omega_vals = []

fields = []

for r in results:

    coh_vals.append(float(r[0]))
    entropy_vals.append(float(r[1]))
    aniso_vals.append(float(r[2]))
    omega_vals.append(float(r[3]))

    fields.append(np.array(r[4]))

coh_vals = np.array(coh_vals)
entropy_vals = np.array(entropy_vals)
aniso_vals = np.array(aniso_vals)
omega_vals = np.array(omega_vals)

# ============================================================
# CLASSIFICATION
# ============================================================

labels = []

for a in aniso_vals:

    if a < 0.03:
        labels.append("ISOTROPIC")

    elif a < 0.10:
        labels.append("WEAK BREAKING")

    else:
        labels.append("STRONG BREAKING")

# ============================================================
# PRINT RESULTS
# ============================================================

print("\n======================================")
print("FINAL ISOTROPY ANALYSIS")
print("======================================")

for i in range(len(AY_VALUES)):

    print(
        f"AY={float(AY_VALUES[i]):.3f} | "
        f"A={aniso_vals[i]:.6f} | "
        f"Ω={omega_vals[i]:.6f} | "
        f"{labels[i]}"
    )

# ============================================================
# PLOTS
# ============================================================

plt.figure(figsize=(14,10))

plt.subplot(2,2,1)
plt.plot(np.array(AY_VALUES), aniso_vals)
plt.xlabel("AY")
plt.ylabel("Spectral anisotropy")
plt.title("Isotropy RG Flow")

plt.subplot(2,2,2)
plt.plot(np.array(AY_VALUES), coh_vals)
plt.xlabel("AY")
plt.ylabel("Coherence")
plt.title("Persistence Coherence")

plt.subplot(2,2,3)
plt.plot(np.array(AY_VALUES), entropy_vals)
plt.xlabel("AY")
plt.ylabel("Entropy")
plt.title("Spectral Entropy")

plt.subplot(2,2,4)
plt.plot(np.array(AY_VALUES), omega_vals)
plt.xlabel("AY")
plt.ylabel("Ω")
plt.title("Persistence Metric")

plt.tight_layout()
plt.show()

# ============================================================
# PHASE DIAGRAM
# ============================================================

phase = np.zeros((1, len(labels)))

for i, lab in enumerate(labels):

    if lab == "ISOTROPIC":
        phase[0,i] = 0

    elif lab == "WEAK BREAKING":
        phase[0,i] = 1

    else:
        phase[0,i] = 2

plt.figure(figsize=(14,2))

plt.imshow(
    phase,
    aspect="auto"
)

plt.yticks([])

plt.xticks(
    np.arange(len(AY_VALUES)),
    [f"{float(v):.2f}" for v in AY_VALUES],
    rotation=90
)

plt.title("Persistence Symmetry Phase Diagram")

plt.colorbar(
    label="0=Iso | 1=Weak | 2=Strong"
)

plt.tight_layout()
plt.show()

# ============================================================
# SHOW REPRESENTATIVE FIELDS
# ============================================================

indices = [
    0,
    len(fields)//2,
    -1
]

plt.figure(figsize=(15,5))

for i, idx in enumerate(indices):

    plt.subplot(1,3,i+1)

    plt.imshow(fields[idx])

    plt.title(
        f"AY={float(AY_VALUES[idx]):.2f}\n"
        f"{labels[idx]}"
    )

    plt.axis("off")

plt.tight_layout()
plt.show()
