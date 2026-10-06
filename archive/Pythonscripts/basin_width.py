import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def basin_width(bias_levels, kicks, steps=1500):
    widths = []

    for bias in bias_levels:
        recoveries = []

        for kick in kicks:
            model = CoreToyModel(genome_coupling_bias=bias)

            # stabiliser først
            for _ in range(500):
                model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})

            # gi spark
            model.C = np.clip(model.C + kick, 0.0, 1.0)

            Cs = []
            for _ in range(steps):
                state = model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.01})
                Cs.append(state["coherence"])

            recovered = abs(np.mean(Cs[-200:]) - 0.5) < 0.01
            recoveries.append(recovered)

        widths.append(np.sum(recoveries) / len(kicks))

    return widths

bias = np.linspace(-0.2, 0.2, 60)
kicks = np.linspace(-0.4, 0.4, 30)

width = basin_width(bias, kicks)

plt.plot(bias, width)
plt.xlabel("Coupling bias")
plt.ylabel("Recovery probability")
plt.title("Basin width rundt C≈0.5")
plt.show()