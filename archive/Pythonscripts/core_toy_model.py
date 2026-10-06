import numpy as np
import random

class CoreToyModel:
    def __init__(
        self,
        coherence=0.5,
        energy=0.5,
        genome_coupling_bias=0.0,
        genome_noise_sensitivity=1.0,
        genome_metabolic_efficiency=1.0,
        dt=0.1,
        critical_threshold=0.2,
    ):
        self.C = coherence
        self.E = energy

        self.genome_coupling_bias = genome_coupling_bias
        self.genome_noise_sensitivity = genome_noise_sensitivity
        self.genome_metabolic_efficiency = genome_metabolic_efficiency

        self.dt = dt
        self.critical_threshold = critical_threshold

        self.coherence_integral = 0.5
        self.prev_C = self.C

    def clamp(self, x, lo=0.0, hi=1.0):
        return max(lo, min(hi, x))

    def smoothstep(self, x, e0, e1):
        if e1 == e0:
            return 0.0
        t = self.clamp((x - e0) / (e1 - e0))
        return t * t * (3 - 2 * t)

    def step(self, perturb):
        # forventer dict med: {"coherence": float, "energy": float, "entropy": float}
        input_signal = perturb.get("coherence", 0.5)
        input_energy = perturb.get("energy", 0.0)
        entropy = perturb.get("entropy", 0.0)

        # normalisert felt
        Cn = (self.C - 0.5) * 2.0
        In = (input_signal - 0.5) * 2.0
        E = self.E
        I = self.clamp(self.coherence_integral)

        order = abs(Cn)

        # kontrollparameter
        alpha = (E - self.critical_threshold) * 2.0
        alpha = min(1.5, alpha)

        vitality = self.smoothstep(E, 0.02, self.critical_threshold + 0.2) * \
                   self.smoothstep(order, 0.0, 0.2)

        # dynamikk
        reaction = (alpha * Cn) - (Cn ** 3)

        base_coupling = 0.3 - 0.15 * I
        coupling = (base_coupling + self.genome_coupling_bias) * vitality

        diffusion = coupling * (In - Cn)

        noise_amp = (entropy + 0.25 * E) * self.genome_noise_sensitivity
        noise = noise_amp * random.uniform(-0.2, 0.2)

        dC = (reaction + diffusion + noise) * self.dt
        Cn_new = Cn + dC

        # tilbake til [0,1]
        C_new = self.clamp((Cn_new / 2.0) + 0.5)

        # metabolisme
        phase_match = 1.0 - abs(C_new - input_signal)
        resonance = (phase_match * 2.0) - 1.0

        harvest = resonance * vitality * self.genome_metabolic_efficiency * (0.5 + 0.5 * order)
        intake = input_energy * harvest * 0.4

        movement_cost = abs(dC) * 0.12
        entropy_leak = (1.0 - abs(Cn_new)) * 0.01
        structural_cost = (abs(Cn_new) ** 2) * 0.05

        expense = (movement_cost + entropy_leak + structural_cost) * (0.1 + 0.9 * vitality)

        net = intake - expense
        self.E += net
        self.E = self.clamp(self.E, -2.0, 2.0)

        # oppdater state
        self.prev_C = C_new
        self.C = C_new
        self.coherence_integral = 0.98 * self.coherence_integral + 0.02 * self.C

        return {
            "coherence": self.C,
            "energy": self.E,
            "integral": self.coherence_integral,
        }
