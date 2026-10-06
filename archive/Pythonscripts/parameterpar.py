def fitness_map(noise_levels, bias_levels, target=0.8, runs=10, steps=400):
    fit = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            vals = []

            for _ in range(runs):
                model = CoreToyModel(
                    genome_noise_sensitivity=noise,
                    genome_coupling_bias=bias
                )

                for _ in range(steps):
                    state = model.step({
                        "coherence": 0.6,
                        "energy": 0.1,
                        "entropy": 0.02
                    })

                vals.append(state["coherence"])

            meanC = np.mean(vals)
            fit[i, j] = -abs(meanC - target)

    return fit