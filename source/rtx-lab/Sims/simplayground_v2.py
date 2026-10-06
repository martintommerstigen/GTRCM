#!/usr/bin/env python3
"""
GTRCM PLAYGROUND – METABOLIC DIVERSITY
Steg 2: Metabolsk differensiering (ingen fortid, ingen identitet)

- Alle noder lever kun i nåtid
- Hver node har ulik metabolsk respons
- Ingen global attractor tillates
- Lek = lokal utforskning under homeostatiske rammer
"""

import random
import math
import time

# -----------------------------
# Konfigurasjon
# -----------------------------

NUM_NODES = 512
DT = 0.1
STEPS = 3000
LOG_INTERVAL = 50

# Globale grenser (fysiske, ikke normative)
ENTROPY_MIN = 0.0
ENTROPY_MAX = 1.0

# -----------------------------
# Node-definisjon
# -----------------------------

class Node:
    def __init__(self):
        # Tilstand (kun nåtid)
        self.state = random.uniform(0.0, 1.0)

        # Metabolsk differensiering
        self.target = random.uniform(0.2, 0.8)          # homeostatisk preferanse
        self.tau = random.uniform(0.5, 3.0)              # treghet (respons-tid)
        self.noise = random.uniform(0.0005, 0.01)        # intern spontanitet
        self.coupling = random.uniform(0.01, 0.15)       # sosial følsomhet

    def update(self, neighbors):
        # Lokal feltpåvirkning
        if neighbors:
            mean_neighbor = sum(n.state for n in neighbors) / len(neighbors)
        else:
            mean_neighbor = self.state

        # Homeostatisk drift
        homeo_force = (self.target - self.state) / self.tau

        # Sosial kobling
        social_force = self.coupling * (mean_neighbor - self.state)

        # Spontan lek (støy)
        noise_force = random.uniform(-self.noise, self.noise)

        # Total endring
        self.state += DT * (homeo_force + social_force + noise_force)

        # Fysiske grenser
        self.state = max(ENTROPY_MIN, min(ENTROPY_MAX, self.state))

# -----------------------------
# Hjelpefunksjoner
# -----------------------------

def entropy(nodes):
    mean = sum(n.state for n in nodes) / len(nodes)
    return sum(abs(n.state - mean) for n in nodes) / len(nodes)

def mean_coherence(nodes):
    diffs = []
    for i in range(len(nodes)):
        for j in range(i + 1, min(i + 5, len(nodes))):
            diffs.append(abs(nodes[i].state - nodes[j].state))
    if not diffs:
        return 0.0
    return 1.0 - (sum(diffs) / len(diffs))

def apathetic_count(nodes, eps=1e-4):
    count = 0
    for n in nodes:
        if abs(n.target - n.state) < eps:
            count += 1
    return count

def neighborhood(nodes, index, radius=3):
    start = max(0, index - radius)
    end = min(len(nodes), index + radius + 1)
    return [nodes[i] for i in range(start, end) if i != index]

# -----------------------------
# Simulasjon
# -----------------------------

def run():
    nodes = [Node() for _ in range(NUM_NODES)]

    print("\n--- GTRCM PLAYGROUND START (METABOLIC DIVERSITY) ---\n")

    t = 0.0
    for step in range(STEPS):
        # Oppdater alle noder
        for i, node in enumerate(nodes):
            node.update(neighborhood(nodes, i))

        # Logging
        if step % LOG_INTERVAL == 0:
            e = entropy(nodes)
            coh = mean_coherence(nodes)
            apathetic = apathetic_count(nodes)

            print(
                f"t={t:6.1f} | "
                f"entropy={e:0.3f} | "
                f"mean_coh={coh:0.3f} | "
                f"apathetic={apathetic}"
            )

        t += DT

    print("\n--- GTRCM PLAYGROUND END ---\n")

# -----------------------------
# Kjør
# -----------------------------

if __name__ == "__main__":
    run()
