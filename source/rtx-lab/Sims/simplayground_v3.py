# sim.py
# GTRCM Playground – Step 3: Adaptive Metabolism
# ---------------------------------------------
# Én ny mekanisme:
#   - Targets er dynamiske, men ekstremt trege
# Alt annet er beholdt for å sikre kontinuitet.

import numpy as np

# -----------------
# Konstanter
# -----------------
N = 512
DT = 0.1
T_MAX = 300.0
LOG_DT = 5.0

NOISE = 0.002
SOCIAL_FORCE = 0.04
TARGET_PULL = 0.06

TARGET_DRIFT_RATE = 0.002   # <-- NYTT: metabolsk treghet
TARGET_NOISE = 0.0003

APATHY_E = 0.15
APATHY_H = 0.15

np.random.seed(1)

# -----------------
# Init noder
# -----------------
state = np.random.rand(N)
target = np.random.rand(N)

energy = np.random.rand(N)
health = np.random.rand(N)

# nabo-graf (ring)
neighbors = [(i - 1) % N for i in range(N)], [(i + 1) % N for i in range(N)]
neighbors = list(zip(neighbors[0], neighbors[1]))

# -----------------
# Hjelpefunksjoner
# -----------------
def clamp(x):
    return np.clip(x, 0.0, 1.0)

def coherence(x):
    return 1.0 - np.std(x)

# -----------------
# Simulasjon
# -----------------
t = 0.0
next_log = 0.0

print("\n--- GTRCM PLAYGROUND START (ADAPTIVE METABOLISM) ---\n")

while t <= T_MAX:

    # ---- sosialt felt ----
    mean_state = state.mean()

    # ---- lokal differanse ----
    local_diff = np.zeros(N)
    for i, (l, r) in enumerate(neighbors):
        local_diff[i] = 0.5 * ((state[l] - state[i]) + (state[r] - state[i]))

    # ---- metabolsk target-drift (NYTT) ----
    # Target beveger seg svakt:
    # - mot lokal stabilitet
    # - bort fra konstant mismatch
    mismatch = state - target
    target += (
        - TARGET_DRIFT_RATE * mismatch
        + TARGET_DRIFT_RATE * local_diff
        + np.random.randn(N) * TARGET_NOISE
    )
    target = clamp(target)

    # ---- dynamikk ----
    state += (
        - TARGET_PULL * (state - target)
        + SOCIAL_FORCE * (mean_state - state)
        + np.random.randn(N) * NOISE
    )
    state = clamp(state)

    # ---- energi / helse ----
    energy -= 0.001 + np.abs(state - target) * 0.01
    health -= 0.001 + np.abs(local_diff) * 0.01

    energy = clamp(energy)
    health = clamp(health)

    # ---- logging ----
    if t >= next_log:
        entropy = np.std(state)
        coh = coherence(state)
        apathetic = np.sum((energy < APATHY_E) & (health < APATHY_H))

        print(
            f"t={t:6.1f} | "
            f"entropy={entropy:0.3f} | "
            f"mean_coh={coh:0.3f} | "
            f"apathetic={apathetic}"
        )

        next_log += LOG_DT

    t += DT

print("\n--- GTRCM PLAYGROUND END ---\n")
