import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def slow_bias_drift(bias_start=-0.2, bias_end=0.2, steps=3000):
    model = CoreToyModel()
    biases = np.linspace(bias_start, bias_end, steps)
    Cs = []

    for b in biases:
        model.genome_coupling_bias = b
        state = model.step({"coherence":0.5,"energy":0.0,"entropy":0.0})
        Cs.append(state["coherence"])

    return biases, Cs

b, C = slow_bias_drift()

plt.plot(b, C)
plt.xlabel("Coupling bias (slow drift)")
plt.ylabel("Coherence")
plt.title("Adiabatic respons – følger eller hopper systemet?")
plt.show()