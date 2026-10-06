import numpy as np

class CoreToyModel:
    def __init__(self,
                 noise_sensitivity=1.0,
                 coupling_bias=0.0,
                 metabolic_efficiency=1.0,
                 seed=None):
        self.rng = np.random.default_rng(seed)

        # Tilstand
        self.C = 0.5   # koherens [0,1]
        self.E = 0.5   # energi-reserve [0,1]

        # "Genom"
        self.noise_sensitivity = noise_sensitivity
        self.coupling_bias = coupling_bias
        self.metabolic_efficiency = metabolic_efficiency

        # Konstanter (forenklet fra Swift-modellen)
        self.dt = 0.1
        self.critical_threshold = 0.2
        self.basal_metabolism = 0.01
        self.action_cost = 0.1

        self.prev_C = 0.0

    def clamp(self, x, lo=0.0, hi=1.0):
        return max(lo, min(hi, x))

    def smoothstep(self, x, e0, e1):
        if e1 == e0:
            return 0.0
        t = self.clamp((x - e0) / (e1 - e0))
        return t * t * (3 - 2 * t)

    def step(self, perturb):
        """
        perturb: dict med nøkler:
            - "energy": ekstern energipåvirkning
            - "info": informasjons/koherens-signal (0..1)
        """
        # Hent feltene eksplisitt
        input_signal = perturb.get("info", 0.5)
        input_energy = perturb.get("energy", 0.0)

        # Normaliser til [-1,1]
        Cn = (self.C - 0.5) * 2.0
        In = (input_signal - 0.5) * 2.0
        order = abs(Cn)

        # Kontrollparameter (mildere enn original)
        alpha = (self.E - self.critical_threshold) * 2.0
        alpha = min(1.5, alpha)

        vitality = self.smoothstep(self.E, 0.02, self.critical_threshold + 0.2) \
                   * self.smoothstep(order, 0.0, 0.2)

        # Landau-dynamikk (reaksjon + kobling + støy)
        reaction = (alpha * Cn) - (Cn ** 3)

        coupling = (0.3 + self.coupling_bias) * vitality
        diffusion = coupling * (In - Cn)

        noise_amp = (0.1 + 0.2 * order) * self.noise_sensitivity
        noise = noise_amp * self.rng.uniform(-0.2, 0.2)

        dC = (reaction + diffusion + noise) * self.dt
        Cn_new = Cn + dC

        # Litt treghet
        inertia = 0.85
        Cn_stab = inertia * Cn_new + (1 - inertia) * self.prev_C
        self.prev_C = Cn_stab

        self.C = self.clamp((Cn_stab / 2.0) + 0.5)

        # Metabolsk regnskap
        phase_match = 1.0 - abs(self.C - input_signal)
        resonance = (phase_match * 2.0) - 1.0

        harvest = resonance * vitality * self.metabolic_efficiency * (0.5 + 0.5 * order)
        intake = input_energy * harvest * 0.4

        movement_cost = abs(dC) * self.action_cost
        structural_cost = (order ** 2) * 0.05
        entropy_leak = (1.0 - order) * 0.01

        basal = self.basal_metabolism * vitality
        expense = (basal + movement_cost + structural_cost + entropy_leak) * (0.1 + 0.9 * vitality)

        net = intake - expense
        self.E = self.clamp(self.E + net)

        # Sult-kollaps
        starvation = self.smoothstep(self.E, 0.0, 0.15)
        self.C *= starvation

        return {
            "C": self.C,
            "E": self.E,
            "order": order,
            "net": net
        }