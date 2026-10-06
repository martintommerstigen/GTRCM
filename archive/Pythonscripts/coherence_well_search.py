import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def find_coherence_wells(
    bias_range=(-0.2, 0.2),
    noise_range=(0.5, 1.5),
    resolution=40,
    trials=5
):
    biases = np.linspace(*bias_range, resolution)
    noises = np.linspace(*noise_range, resolution)

    wells = np.zeros((resolution, resolution))

    for i, cb in enumerate(biases):
        for j, ns in enumerate(noises):
            final_cs = []
            for t in range(trials):
                model = CoreToyModel(
                    coupling_bias=cb,
                    noise_sensitivity=ns,
                    seed=t
                )
                c_final = model.run()
                final_cs.append(c_final)

            # mål: stabil attractor = gjennomsnittlig slutt-koherens
            wells[j, i] = np.mean(final_cs)

    return biases, noises, wells


if __name__ == "__main__":
    cb, ns, wells = find_coherence_wells()

    plt.figure(figsize=(8, 6))
    plt.imshow(
        wells,
        origin="lower",
        extent=[cb[0], cb[-1], ns[0], ns[-1]],
        aspect="auto"
    )
    plt.colorbar(label="Stabil koherens (attractor)")
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")
    plt.title("Koherens-brønner i parameterrommet")
    plt.show()

    np.save("coherence_wells.npy", wells)