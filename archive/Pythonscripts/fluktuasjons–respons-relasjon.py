import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def fluctuation_response(bias_levels, steps=2000):
    variances = []
    responses = []

    for bias in bias_levels:
        model = CoreToyModel(genome_coupling_bias=bias)
        Cs = []

        for _ in range(steps):
            state = model.step({"coherence":0.5,"energy":0.0,"entropy":0.0})
            Cs.append(state["coherence"])

        varC = np.var(Cs)
        variances.append(varC)

        # liten impuls
        model = CoreToyModel(genome_coupling_bias=bias)
        base = model.step({"coherence":0.5,"energy":0.0,"entropy":0.0})["coherence"]
        pert = model.step({"coherence":0.6,"energy":0.0,"entropy":0.0})["coherence"]
        responses.append(abs(pert-base))

    return variances, responses

bias = np.linspace(-0.2,0.2,40)
varC, resp = fluctuation_response(bias)

plt.scatter(varC, resp)
plt.xlabel("Varians")
plt.ylabel("Respons på liten impuls")
plt.title("Fluktuasjon–respons-relasjon")
plt.show()