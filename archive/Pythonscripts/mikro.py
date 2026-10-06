import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def fine_bias_scan(center=0.168, span=0.01, points=200):
    biases = np.linspace(center - span, center + span, points)
    means = []

    for b in biases:
        model = CoreToyModel(genome_coupling_bias=b)
        Cs = []

        for _ in range(500):
            state = model.step({
                "coherence": 0.5,
                "energy": 0.0,
                "entropy": 0.1
            })
            Cs.append(state["coherence"])

        means.append(np.mean(Cs[-100:]))

    return biases, means

biases, means = fine_bias_scan()

plt.plot(biases, means)
plt.xlabel("Coupling bias")
plt.ylabel("Mean coherence (steady state)")
plt.title("Finkornet bifurkasjonssøk rundt mutasjonsområdet")
plt.show()