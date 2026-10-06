import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def tilt_test(bias, init_c_values):
    finals = []
    for c0 in init_c_values:
        model = CoreToyModel(coherence=c0, genome_coupling_bias=bias)
        for _ in range(600):
            model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
        finals.append(model.C)
    return finals

bias = 0.17
inits = np.linspace(0.1, 0.9, 30)
finals = tilt_test(bias, inits)

plt.scatter(inits, finals)
plt.xlabel("Startkoherens")
plt.ylabel("Sluttkoherens")
plt.title(f"Tilstandstesting ved bias={bias}")
plt.show()