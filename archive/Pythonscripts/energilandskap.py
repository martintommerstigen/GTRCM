# energilandskap.py
import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def drift(C0, bias, noise=1.0, samples=200):
    vals = []
    for _ in range(samples):
        model = CoreToyModel(
            coherence=C0,
            genome_noise_sensitivity=noise,
            genome_coupling_bias=bias
        )
        state = model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
        vals.append(state["coherence"] - C0)
    return np.mean(vals)

def potential_curve(bias):
    Cs = np.linspace(0.1, 0.9, 100)
    drifts = np.array([drift(C, bias) for C in Cs])
    V = -np.cumsum(drifts)  # integrer drift -> effektivt potensial
    return Cs, V

bias_values = [0.0, 0.16, 0.17]

plt.figure()
for b in bias_values:
    Cs, V = potential_curve(b)
    plt.plot(Cs, V, label=f"bias={b:.3f}")

plt.xlabel("Coherence C")
plt.ylabel("Effektivt potensial V(C)")
plt.title("Koherens-landskap (brønner = stabile tilstander)")
plt.legend()
plt.show()