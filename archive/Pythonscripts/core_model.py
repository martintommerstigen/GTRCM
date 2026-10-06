# core_model.py
import numpy as np

def clamp(x, lo=0.0, hi=1.0):
    if np.isnan(x) or np.isinf(x):
        return 0.0
    return max(lo, min(hi, x))


class CoreToyModel:
    """
    Minimal Python-port av CoreDynamics for målinger.
    Ikke full fysikk – men riktig struktur:
    - Landau-bifurkasjon
    - viskositet
    - metabolsk støy
    - historisk treghet
    """

    def __init__(
        self,
        genome_noise_sensitivity=1.0,
        genome_coupling_bias=0.0,
        genome_metabolic_efficiency=1.0,
    ):
        self.coherence = 0.5
        self.energy = 0.5
        self.integral = 0.5
        self.prev_C = 0.0

        self.noise_sens = genome_noise_sensitivity
        self.bias = genome_coupling_bias
        self.eff = genome_metabolic_efficiency

        self.dt = 0.1
        self.critical_threshold = 0.20

    def step(self, energy, coherence, entropy):
        # Normalisert felt [-1, 1]
        C = (self.coherence - 0.5) * 2.0
        input_signal = (coherence - 0.5) * 2.0

        E = clamp(self.energy + energy * 0.01)
        I = clamp(self.integral)
        order = abs(C)

        # Landau-kontrollparameter
        alpha = min(1.5, (E - self.critical_threshold) * 2.0)

        # Viskositet
        dCdt = (C - self.prev_C) / self.dt
        viscosity = 4.0 * dCdt * dCdt

        # Termodynamisk støy
        metabolic_heat = E * 0.25
        structural_instability = (1.0 - min(1.0, max(0.0, alpha))) * 0.4
        anti_crystal_noise = order * 0.2

        noise_amp = (
            entropy
            + metabolic_heat
            + structural_instability
            + anti_crystal_noise
        ) * self.noise_sens

        noise = noise_amp * np.random.uniform(-0.2, 0.2)

        # Krefter
        reaction = (alpha * C) - (C ** 3)

        inertia = 0.80 + (0.17 * I)
        coupling = (0.30 - 0.15 * I) + self.bias

        diffusion = coupling * (input_signal - C)
        dissipation = -viscosity * dCdt

        # Integrasjon
        dC = (reaction + diffusion + dissipation + noise) * self.dt
        C_new = C + dC

        # Historisk treghet
        C_stab = (inertia * C_new) + ((1.0 - inertia) * self.prev_C)
        self.prev_C = C_stab

        self.coherence = clamp((C_stab / 2.0) + 0.5)

        # Metabolsk oppdatering (enkel versjon)
        intake = energy * self.eff * 0.1
        cost = abs(dC) * 0.05 + (1.0 - order) * 0.01
        self.energy = clamp(self.energy + intake - cost)

        # Integral (hukommelse)
        self.integral = 0.98 * self.integral + 0.02 * self.coherence