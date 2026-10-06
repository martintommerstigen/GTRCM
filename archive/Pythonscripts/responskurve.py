# responskurve.py
import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def steady_state_coherence(bias, noise=1.0, steps=600):
    model = CoreToyModel(
        genome_noise_sensitivity=noise,
        genome_coupling_bias=bias
    )

    Cs = []
    for _ in range(steps):
        state = model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
        Cs.append(state["coherence"])

    return np.mean(Cs[-100:])

bias = np.linspace(-0.3, 0.3, 200)
Cvals = [steady_state_coherence(b) for b in bias]

# numerisk derivert = følsomhet
suscept = np.gradient(Cvals, bias)

plt.figure()
plt.plot(bias, Cvals)
plt.xlabel("Coupling bias")
plt.ylabel("Steady-state coherence")
plt.title("Responskurve C*(bias)")
plt.show()

plt.figure()
plt.plot(bias, suscept)
plt.xlabel("Coupling bias")
plt.ylabel("dC/dbias (susceptibilitet)")
plt.title("Følsomhet – hvor mutasjoner betyr mest")
plt.show()