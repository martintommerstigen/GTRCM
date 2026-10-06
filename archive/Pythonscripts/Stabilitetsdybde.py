import numpy as np
from core_toy_model import CoreToyModel

def restoring_force_scan(bias_values, noise=1.0, steps=400, kick=0.02):
    forces = []

    for bias in bias_values:
        model = CoreToyModel(
            genome_coupling_bias=bias,
            genome_noise_sensitivity=noise
        )

        # la systemet finne steady state
        for _ in range(steps):
            model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})

        C_eq = model.C

        # gi et lite spark
        model.C = min(1.0, max(0.0, C_eq + kick))

        # mål hvor raskt det returnerer
        diffs = []
        for _ in range(100):
            model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
            diffs.append(abs(model.C - C_eq))

        # estimert returkraft: hvor raskt avviket krymper
        decay = np.mean(diffs[:10]) - np.mean(diffs[-10:])
        forces.append(decay)

    return np.array(forces)

bias = np.linspace(-0.3, 0.3, 80)
force = restoring_force_scan(bias)

import matplotlib.pyplot as plt
plt.plot(bias, force)
plt.xlabel("Coupling bias")
plt.ylabel("Restoring force (stability depth)")
plt.title("Stabilitetsdybde som funksjon av bias")
plt.show()