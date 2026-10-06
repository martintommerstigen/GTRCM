# ============================================================
# GTRCM_ENTANGLEMENT_TEST_v5.py
# ============================================================
#
# HISTORIKK:
#
# v1:
# - Statisk Bell state
# - Ingen dynamikk
# → Resultat: uniform (ingen entanglement)
#
# v2:
# - Interferens lagt til
# → Fortsatt statisk → ingen struktur
#
# v3:
# - Forsøk på kollapsstruktur
# → Kollapser til én celle (klassisk)
#
# v4:
# - Iterativ dynamikk (STEPS > 1)
# → Litt struktur, men fortsatt nesten uniform
#
# PROBLEM IDENTIFISERT:
# - env_A og env_B var uavhengige
# → Systemene var IKKE koblet
#
# v5 (DENNE):
# - Felles miljø (shared relational field)
# → faktisk entanglement kan oppstå
#
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------

N = 2
DIM = N * N
RUNS = 4000
STEPS = 20   # ↑ viktig: mer dynamikk
PHASE_SCALE = 0.4


# ------------------------------------------------------------
# INDEXERING
# ------------------------------------------------------------

def idx(a, b):
    return a * N + b


# ------------------------------------------------------------
# INITIAL STATE (Bell)
# ------------------------------------------------------------

def bell_state():
    psi = np.zeros(DIM, dtype=complex)
    psi[idx(0,0)] = 1/np.sqrt(2)
    psi[idx(1,1)] = 1/np.sqrt(2)
    return psi


# ------------------------------------------------------------
# EVOLUTION (FIXED: SHARED ENVIRONMENT)
# ------------------------------------------------------------

def evolve(state):
    # 🔥 KRITISK ENDRING:
    # ÉN delt kilde → skaper korrelasjon
    env = np.random.randn(N)

    new_state = np.zeros(DIM, dtype=complex)

    for i in range(DIM):
        total = 0+0j
        ai, bi = divmod(i, N)

        for j in range(DIM):
            aj, bj = divmod(j, N)

            # Relasjonell struktur
            same_a = 1 if ai == aj else -1
            same_b = 1 if bi == bj else -1
            correlation = same_a * same_b

            # 🔥 Felles felt påvirker begge subsystemer
            phase_A = env[ai] - env[aj]
            phase_B = env[bi] - env[bj]

            phase = np.exp(1j * (phase_A + phase_B) * correlation * PHASE_SCALE)

            total += state[j] * phase

        new_state[i] = total

    # Normalisering (kritisk)
    new_state /= np.linalg.norm(new_state)

    return new_state


# ------------------------------------------------------------
# COLLAPSE (Born rule)
# ------------------------------------------------------------

def collapse(state):
    probs = np.abs(state)**2
    probs /= np.sum(probs)

    choice = np.random.choice(DIM, p=probs)

    a = choice // N
    b = choice % N

    return a, b


# ------------------------------------------------------------
# RUN EXPERIMENT
# ------------------------------------------------------------

def run():
    joint_counts = np.zeros((N, N))

    for _ in range(RUNS):
        state = bell_state()

        # 🔥 DYNAMIKK OVER TID
        for _ in range(STEPS):
            state = evolve(state)

        a, b = collapse(state)
        joint_counts[a, b] += 1

    joint_probs = joint_counts / RUNS

    print("\nJoint probabilities:")
    print(joint_probs)

    return joint_probs


# ------------------------------------------------------------
# VISUALISERING
# ------------------------------------------------------------

def plot(joint):
    plt.imshow(joint, cmap='viridis')
    plt.colorbar()
    plt.title("Joint Measurement Distribution (Shared Field)")
    plt.xlabel("Qubit B")
    plt.ylabel("Qubit A")
    plt.show()


# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__ == "__main__":
    joint = run()
    plot(joint)