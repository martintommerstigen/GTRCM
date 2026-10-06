# relaxasjonstid_scan.py
import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def relaxation_time(model, perturb_amp=0.2, steps=400):
    # gi et lite støt i koherens-signalet
    target = model.C
    times = []

    for t in range(steps):
        if t == 0:
            perturb = {"coherence": model.C + perturb_amp, "energy": 0.0, "entropy": 0.0}
        else:
            perturb = {"coherence": 0.5, "energy": 0.0, "entropy": 0.0}

        state = model.step(perturb)
        diff = abs(state["coherence"] - target)
        times.append(diff)

    # relaxasjonstid ~ når vi er tilbake nær utgangspunktet
    for i, d in enumerate(times):
        if d < 0.01:
            return i
    return steps

def relaxation_map(noise_levels, bias_levels):
    tau = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            model = CoreToyModel(
                genome_noise_sensitivity=noise,
                genome_coupling_bias=bias
            )
            tau[i, j] = relaxation_time(model)

    return tau

noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

tau = relaxation_map(noise, bias)

plt.imshow(tau, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Relaxasjonstid (kritisk slowing down)")
plt.colorbar(label="Tid til likevekt")
plt.show()