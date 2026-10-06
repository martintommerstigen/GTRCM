import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def shock_resilience(bias_levels, impulse=1.5, steps=2000):
    resilience = []

    for bias in bias_levels:
        model = CoreToyModel(genome_coupling_bias=bias)

        # stabiliser
        for _ in range(500):
            model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})

        # sjokk
        for _ in range(20):
            model.step({"coherence": 0.5, "energy": impulse, "entropy": 0.2})

        # recovery
        Cs = []
        for _ in range(steps):
            state = model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.01})
            Cs.append(state["coherence"])

        resilience.append(np.mean(Cs[-200:]))

    return resilience

bias = np.linspace(-0.2, 0.2, 60)
res = shock_resilience(bias)

plt.plot(bias, res)
plt.xlabel("Coupling bias")
plt.ylabel("Post-shock coherence")
plt.title("Metabolsk sjokktoleranse vs bias")
plt.show()