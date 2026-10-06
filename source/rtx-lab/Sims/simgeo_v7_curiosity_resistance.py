import numpy as np

# =========================
# GTRCM — Curiosity Field
# =========================

# --- Konstanter ---
N_NODES = 512
DIM = 3

DT = 0.1
FIELD_TICK = 5.0
SIM_TIME = 300.0

# Energi / entropi
BASE_NOISE = 0.02
ENERGY_DECAY = 0.001

# Feltparametre
MEMORY_LERP = 0.02
RESISTANCE_LERP = 0.01
MAX_RESISTANCE = 1.5
MIN_RESISTANCE = 0.3

CURIOSITY_GAIN = 0.015
HABITUATION_GAIN = 0.02

# Apati-definisjon
APATHY_ENERGY = 0.15
APATHY_ENTROPY = 0.15


# =========================
# Initielle tilstander
# =========================

nodes = {
    "pos": np.random.randn(N_NODES, DIM),
    "vel": np.random.randn(N_NODES, DIM) * 0.1,
    "entropy": np.random.rand(N_NODES),
    "energy": np.random.rand(N_NODES),
}

field = {
    "memory": np.zeros(DIM),
    "resistance": 1.0
}

# Logging
def metrics(t):
    ent = nodes["entropy"].mean()
    var = nodes["pos"].var(axis=0).mean()
    coherence = np.exp(-var)
    apathetic = np.sum(
        (nodes["energy"] < APATHY_ENERGY) &
        (nodes["entropy"] < APATHY_ENTROPY)
    )
    print(
        f"t={t:4.0f} | entropy={ent:6.3f} | "
        f"mean_coh={coherence:6.3f} | apathetic={apathetic}"
    )


# =========================
# Feltoppdatering
# =========================

def update_field():
    global field

    mean_pos = nodes["pos"].mean(axis=0)
    drift = mean_pos - field["memory"]

    # Feltminne (topografi)
    field["memory"] += MEMORY_LERP * drift

    # Slitasje: mye brukt sti → mer motstand
    usage = np.linalg.norm(drift)
    resistance_delta = (
        HABITUATION_GAIN * usage
        - CURIOSITY_GAIN / (usage + 1e-6)
    )

    field["resistance"] += RESISTANCE_LERP * resistance_delta
    field["resistance"] = np.clip(
        field["resistance"],
        MIN_RESISTANCE,
        MAX_RESISTANCE
    )


# =========================
# Node-dynamikk
# =========================

def node_step():
    # Feltretning
    direction = field["memory"] - nodes["pos"]

    # Motstand demper velkjente retninger
    vel_update = direction / (field["resistance"] + 1e-6)

    # Støy = lek
    noise = np.random.randn(N_NODES, DIM) * BASE_NOISE

    nodes["vel"] += vel_update * DT + noise
    nodes["pos"] += nodes["vel"] * DT

    # Entropi
    nodes["entropy"] += (
        np.linalg.norm(noise, axis=1) * 0.5
        - 0.01 * np.linalg.norm(vel_update, axis=1)
    )
    nodes["entropy"] = np.clip(nodes["entropy"], 0, 1)

    # Energi
    nodes["energy"] -= ENERGY_DECAY + nodes["entropy"] * 0.005
    nodes["energy"] = np.clip(nodes["energy"], 0, 1)


# =========================
# Simulasjonsloop
# =========================

print("\n--- GTRCM CURIOSITY RESISTANCE FIELD START ---\n")

t = 0.0
next_field = 0.0

while t <= SIM_TIME:

    if t >= next_field:
        update_field()
        next_field += FIELD_TICK

    node_step()

    if int(t) % 5 == 0:
        metrics(t)

    t += DT

print("\n--- GTRCM CURIOSITY RESISTANCE FIELD END ---\n")
