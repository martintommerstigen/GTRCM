# ============================================================
# FILE: GTRCM_UNIVERSALITY_LAB_GPU.py
# ============================================================

import os
os.environ["XLA_PYTHON_CLIENT_PREALLOCATE"] = "false"
os.environ["XLA_PYTHON_CLIENT_MEM_FRACTION"] = "0.65"

import time
import itertools
import warnings

import jax
import jax.numpy as jnp

import numpy as np
import matplotlib.pyplot as plt

from tqdm import tqdm

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import DBSCAN

warnings.filterwarnings("ignore")

# ============================================================
# GPU INFO
# ============================================================

print("\n===================================")
print("GTRCM UNIVERSALITY LAB")
print("===================================")

devices = jax.devices()

print(len(devices))

for d in devices:
    print(d.device_kind.encode())

print("===================================")

# ============================================================
# GLOBALS
# ============================================================

EPS = 1e-8

N = 128
DX = 0.25
DT = 0.0015

STEPS = 4000
RG_INTERVAL = 200

# ============================================================
# PARAMETER SPACE
# ============================================================

MU_VALUES = np.linspace(0.4, 2.0, 6)
G4_VALUES = np.linspace(0.5, 2.5, 6)
G6_VALUES = np.linspace(0.2, 1.2, 4)

AX_VALUES = np.linspace(0.7, 1.3, 4)
AY_VALUES = np.linspace(0.7, 1.3, 4)

NOISE_VALUES = np.linspace(0.0, 0.08, 5)

SEEDS = np.arange(5)

# ============================================================
# GRID
# ============================================================

x = jnp.linspace(-12, 12, N)
y = jnp.linspace(-12, 12, N)

X, Y = jnp.meshgrid(x, y)

R2 = X**2 + Y**2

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

    fk = jnp.abs(
        jnp.fft.fft2(phi)
    )**2

    pk = fk / (
        jnp.sum(fk) + EPS
    )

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

    return jnp.abs(gx - gy) / (
        gx + gy + EPS
    )

def boundedness(phi):

    return 1.0 / (
        1.0 + jnp.max(jnp.abs(phi))
    )

def persistence_metric(
    coh,
    entropy,
    aniso,
    bound,
    drift
):

    return (
        coh
        * bound
        * (1.0 - aniso)
    ) / (
        1.0 + entropy + drift
    )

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
        jnp.repeat(
            pooled,
            2,
            axis=0
        ),
        2,
        axis=1
    )

    up = up[:N,:N]

    up /= (
        jnp.max(jnp.abs(up)) + EPS
    )

    return up

# ============================================================
# LAPLACIAN
# ============================================================

def laplacian(phi, ax, ay):

    xp = jnp.roll(phi, 1, axis=1)
    xm = jnp.roll(phi,-1, axis=1)

    yp = jnp.roll(phi, 1, axis=0)
    ym = jnp.roll(phi,-1, axis=0)

    dxx = ax * (
        xp - 2*phi + xm
    ) / DX**2

    dyy = ay * (
        yp - 2*phi + ym
    ) / DX**2

    return dxx + dyy

# ============================================================
# INITIAL CONDITION
# ============================================================

def build_seed(seed_id, noise_amp):

    key = jax.random.PRNGKey(seed_id)

    noise = noise_amp * jax.random.normal(
        key,
        (N,N)
    )

    seed = (
        jnp.exp(-R2 / 8.0)
        * jnp.cos(2.0 * X)
    )

    seed += noise

    seed /= (
        jnp.max(jnp.abs(seed)) + EPS
    )

    return seed

# ============================================================
# SINGLE RUN
# ============================================================

def run_system(
    mu,
    g4,
    g6,
    ax,
    ay,
    noise_amp,
    seed_id
):

    phi = build_seed(
        seed_id,
        noise_amp
    )

    prev_phi = phi

    drift_accum = []

    for t in range(STEPS):

        lap = laplacian(
            phi,
            ax,
            ay
        )

        nonlinear = (
            mu * phi
            - g4 * phi**3
            + g6 * phi**5
        )

        phi = phi + DT * (
            lap + nonlinear
        )

        phi = jnp.clip(
            phi,
            -10.0,
            10.0
        )

        if t % RG_INTERVAL == 0:

            phi = rg_step(phi)

        phi /= (
            jnp.max(jnp.abs(phi)) + EPS
        )

        drift = jnp.mean(
            jnp.abs(phi - prev_phi)
        )

        drift_accum.append(
            drift
        )

        prev_phi = phi

    coh = coherence(phi)

    ent = spectral_entropy(phi)

    aniso = anisotropy(phi)

    bound = boundedness(phi)

    drift = jnp.mean(
        jnp.array(drift_accum)
    )

    omega = persistence_metric(
        coh,
        ent,
        aniso,
        bound,
        drift
    )

    # ========================================================
    # SAFETY SANITIZATION
    # ========================================================

    vals = jnp.array([
        coh,
        ent,
        aniso,
        bound,
        drift,
        omega
    ])

    vals = jnp.nan_to_num(
        vals,
        nan=-999.0,
        posinf=999.0,
        neginf=-999.0
    )

    return np.array(vals)

# ============================================================
# PARAMETER GRID
# ============================================================

PARAMS = list(itertools.product(
    MU_VALUES,
    G4_VALUES,
    G6_VALUES,
    AX_VALUES,
    AY_VALUES,
    NOISE_VALUES,
    SEEDS
))

print(f"Total runs: {len(PARAMS)}")
print("===================================\n")

# ============================================================
# EXECUTION
# ============================================================

results = []

start = time.time()

for p in tqdm(PARAMS):

    mu, g4, g6, ax, ay, noise_amp, seed_id = p

    vals = run_system(
        mu,
        g4,
        g6,
        ax,
        ay,
        noise_amp,
        seed_id
    )

    results.append([
        mu,
        g4,
        g6,
        ax,
        ay,
        noise_amp,
        seed_id,
        *vals
    ])

end = time.time()

# ============================================================
# RESULTS
# ============================================================

results = np.array(results)

metric_names = [
    "C",
    "S",
    "A",
    "B",
    "D",
    "Omega"
]

U = results[:,7:]

# ============================================================
# SINGULARITY ANALYSIS
# ============================================================

print("\n===================================")
print("SINGULARITY ANALYSIS")
print("===================================")

print(
    "NaN count:",
    np.isnan(U).sum()
)

print(
    "Inf count:",
    np.isinf(U).sum()
)

for i, name in enumerate(metric_names):

    col = U[:,i]

    print("\n-------------------")
    print(name)
    print("-------------------")

    print(
        "min:",
        np.nanmin(col)
    )

    print(
        "max:",
        np.nanmax(col)
    )

    print(
        "mean:",
        np.nanmean(col)
    )

    print(
        "std:",
        np.nanstd(col)
    )

# ============================================================
# FINITE FILTER
# ============================================================

finite_mask = np.isfinite(U).all(axis=1)

U_clean = U[finite_mask]

U_bad = U[~finite_mask]

print("\n===================================")
print("FINITE ANALYSIS")
print("===================================")

print(
    "finite runs:",
    len(U_clean)
)

print(
    "nonfinite runs:",
    len(U_bad)
)

# ============================================================
# REMOVE CONSTANT COLUMNS
# ============================================================

stds = np.std(U_clean, axis=0)

valid_cols = stds > 1e-12

print("\n===================================")
print("VALID OBSERVABLES")
print("===================================")

for i, valid in enumerate(valid_cols):

    print(
        metric_names[i],
        "VALID" if valid else "DEGENERATE"
    )

U_valid = U_clean[:, valid_cols]

valid_metric_names = [
    metric_names[i]
    for i in range(len(metric_names))
    if valid_cols[i]
]

# ============================================================
# STANDARDIZE
# ============================================================

scaler = StandardScaler()

U_scaled = scaler.fit_transform(
    U_valid
)

# ============================================================
# FINAL SANITY CHECK
# ============================================================

mask = np.isfinite(U_scaled).all(axis=1)

U_scaled = U_scaled[mask]

print("\n===================================")
print("POST-SCALING CHECK")
print("===================================")

print(
    "remaining runs:",
    len(U_scaled)
)

print(
    "NaNs after scaling:",
    np.isnan(U_scaled).sum()
)

print(
    "Infs after scaling:",
    np.isinf(U_scaled).sum()
)

# ============================================================
# PCA
# ============================================================

pca = PCA(n_components=2)

U_pca = pca.fit_transform(
    U_scaled
)

# ============================================================
# CLUSTERING
# ============================================================

cluster = DBSCAN(
    eps=0.45,
    min_samples=20
)

labels = cluster.fit_predict(
    U_pca
)

# ============================================================
# SUMMARY
# ============================================================

print("\n===================================")
print("DONE")
print("===================================")

print(
    "Runs:",
    len(results)
)

print(
    "Time:",
    end - start
)

print(
    "Clusters:",
    len(set(labels))
)

print("===================================\n")

# ============================================================
# PLOTS
# ============================================================

plt.figure(figsize=(12,10))

scatter = plt.scatter(
    U_pca[:,0],
    U_pca[:,1],
    c=labels,
    s=8
)

plt.xlabel("PCA-1")
plt.ylabel("PCA-2")

plt.title(
    "GTRCM Universality Landscape"
)

plt.tight_layout()

plt.show()

# ============================================================
# HISTOGRAMS
# ============================================================

fig, axes = plt.subplots(
    2,
    3,
    figsize=(14,8)
)

axes = axes.flatten()

for i, name in enumerate(valid_metric_names):

    idx = valid_metric_names.index(name)

    axes[i].hist(
        U_valid[:,idx],
        bins=40
    )

    axes[i].set_title(name)

plt.tight_layout()

plt.show()

# ============================================================
# CORRELATION MATRIX
# ============================================================

corr = np.corrcoef(
    U_valid.T
)

plt.figure(figsize=(8,7))

plt.imshow(
    corr,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar()

plt.xticks(
    np.arange(len(valid_metric_names)),
    valid_metric_names,
    rotation=45
)

plt.yticks(
    np.arange(len(valid_metric_names)),
    valid_metric_names
)

plt.title(
    "Persistence Observable Correlations"
)

plt.tight_layout()

plt.show()
