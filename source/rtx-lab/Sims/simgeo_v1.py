import numpy as np

# =========================
# CONFIG
# =========================
N_NODES = 512
FIELD_SIZE = 64
STEPS = 300
DT = 0.1

FIELD_DECAY = 0.002
FIELD_INFLUENCE = 0.05
EXPLORATION_NOISE = 0.02

APATHY_THRESHOLD = 1e-4

# =========================
# FIELD (TOPOGRAPHY)
# =========================
field = np.zeros((FIELD_SIZE, FIELD_SIZE), dtype=np.float32)

def laplacian(f):
    return (
        np.roll(f, 1, 0) + np.roll(f, -1, 0) +
        np.roll(f, 1, 1) + np.roll(f, -1, 1) -
        4 * f
    )

# =========================
# NODES
# =========================
pos = np.random.rand(N_NODES, 2) * FIELD_SIZE
vel = np.random.randn(N_NODES, 2) * 0.1

# =========================
# METRICS
# =========================
def entropy(f):
    p = np.abs(f.flatten())
    p /= (p.sum() + 1e-9)
    return -np.sum(p * np.log(p + 1e-9))

def mean_coherence(v):
    norms = np.linalg.norm(v, axis=1) + 1e-9
    dirs = v / norms[:, None]
    mean_dir = np.mean(dirs, axis=0)
    return np.linalg.norm(mean_dir)

# =========================
# SIM LOOP
# =========================
print("\n--- GTRCM GEOMETRIC HYBRID START ---\n")

for step in range(STEPS):
    # Sample field gradient
    ix = np.clip(pos[:, 0].astype(int), 0, FIELD_SIZE - 1)
    iy = np.clip(pos[:, 1].astype(int), 0, FIELD_SIZE - 1)

    grad_x = np.roll(field, -1, 0) - np.roll(field, 1, 0)
    grad_y = np.roll(field, -1, 1) - np.roll(field, 1, 1)

    grads = np.stack([
        grad_x[ix, iy],
        grad_y[ix, iy]
    ], axis=1)

    # Movement = geometry + play
    vel += FIELD_INFLUENCE * grads
    vel += EXPLORATION_NOISE * np.random.randn(N_NODES, 2)

    speed = np.linalg.norm(vel, axis=1)
    apathetic = np.sum(speed < APATHY_THRESHOLD)

    pos += vel * DT
    pos %= FIELD_SIZE  # toroidal space

    # Nodes deform the field (memory as shape)
    for i in range(N_NODES):
        x, y = int(pos[i, 0]), int(pos[i, 1])
        field[x, y] += np.linalg.norm(vel[i])

    # Field diffusion + decay
    field += 0.1 * laplacian(field)
    field *= (1.0 - FIELD_DECAY)

    if step % 5 == 0:
        e = entropy(field)
        c = mean_coherence(vel)
        print(f"t={step:6.1f} | entropy={e:0.3f} | mean_coh={c:0.3f} | apathetic={apathetic}")

print("\n--- GTRCM GEOMETRIC HYBRID END ---\n")
