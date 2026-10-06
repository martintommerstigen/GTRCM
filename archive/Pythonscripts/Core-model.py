import numpy as np

class CoreToyModel:
    def __init__(self,
                 noise_sensitivity=1.0,
                 coupling_bias=0.0,
                 metabolic_efficiency=1.0,
                 seed=None):

        self.rng = np.random.default_rng(seed)

        # Tilstand
        self.C = 0.5  # koherens [0,1]
        self.E = 0.5  # energi-reservoar [0,1]
        self.I = 0.5  # integral (minne)

        # Genom-lignende parametre
        self.noise_sensitivity = noise_sensitivity
        self.coupling_bias = coupling_bias
        self.metabolic_efficiency = metabolic_efficiency

        # Konstanter (mildere enn Swift, for numerisk stabilitet)
        self.dt = 0.05
        self.critical_threshold = 0.2
        self.viscosity = 2.0

    def clamp(self, x, lo=0.0, hi=1.0):
        return min(hi, max(lo, x))

    def smoothstep(self, x, e0, e1):
        if e1 == e0:
            return 0.0
        t = self.clamp((x - e0) / (e1 - e0))
        return t * t * (3.0 - 2.0 * t)

    def step(self, perturb):
        """
        perturb: {"energy": float, "info": float}
        info ~ koherens-input fra miljø
        energy ~ energifelt
        """

        info = perturb.get("info", 0.0)
        energy_input = perturb.get("energy", 0.0)

        # Normaliser til [-1,1]
        Cn = (self.C - 0.5) * 2.0
        In = (info - 0.5) * 2.0

        order = abs(Cn)

        # Vitalitet koblet til både energi og struktur
        vitality = self.smoothstep(self.E, 0.02, self.critical_threshold + 0.2) \
                   * self.smoothstep(order, 0.0, 0.2)

        # Landau-aktig kontrollparameter
        alpha = (self.E - self.critical_threshold) * 2.0
        alpha = min(1.5, alpha)

        # Reaksjonsledd (dobbel-brønn-lignende dynamikk)
        reaction = (alpha * Cn) - (Cn ** 3)

        # Kobling mot input
        coupling = (0.3 + self.coupling_bias) * vitality
        diffusion = coupling * (In - Cn)

        # Viskositet / treghet
        noise = self.noise_sensitivity * self.rng.normal(0.0, 0.05)
        dC = (reaction + diffusion + noise) * self.dt

        Cn_new = Cn + dC
        self.C = self.clamp((Cn_new / 2.0) + 0.5)

        # Energiøkonomi
        phase_match = 1.0 - abs(self.C - info)
        resonance = (phase_match * 2.0) - 1.0

        harvest = resonance * vitality * self.metabolic_efficiency * (0.5 + 0.5 * order)
        intake = energy_input * harvest * 0.4

        structural_cost = (order ** 2) * 0.05
        entropy_leak = (1.0 - order) * 0.01
        basal = 0.01 * vitality

        expense = (basal + entropy_leak + structural_cost) * (0.1 + 0.9 * vitality)

        self.E += (intake - expense)
        self.E = self.clamp(self.E)

        # Integrator (langsom hukommelse)
        self.I = 0.98 * self.I + 0.02 * self.C

        return {
            "C": self.C,
            "E": self.E,
            "I": self.I
        }