use rand::Rng;

#[derive(Debug, Clone)]
pub struct World {
    pub time: f64,
    pub global_coherence: f64,
    pub global_entropy: f64,
    pub resource_flux: f64,
    pub disturbance_field: f64,
    pub negentropy_pulse: f64, // sjeldne frie energi-impulser
}

impl World {
    pub fn new() -> Self {
        Self {
            time: 0.0,
            global_coherence: 0.5,
            global_entropy: 0.5,
            resource_flux: 0.5,
            disturbance_field: 0.0,
            negentropy_pulse: 0.0,
        }
    }

    pub fn tick(&mut self, dt: f64) {
        self.time += dt;

        let mut rng = rand::thread_rng();

        // Langsom sesongmessig bølge
        let seasonal = (self.time * 0.1).sin() * 0.1;

        // Støyfelt
        let noise: f64 = rng.gen_range(-0.02..0.02);

        self.global_entropy = clamp(self.global_entropy + seasonal + noise);
        self.global_coherence = clamp(1.0 - self.global_entropy);

        self.disturbance_field =
            clamp_signed(self.disturbance_field * 0.98 + noise * 0.5);

        // Sjeldne negentropiske impulser (lyn i ursuppa)
        if rng.gen::<f64>() < 0.002 {
            self.negentropy_pulse = rng.gen_range(0.2..0.6);
        } else {
            self.negentropy_pulse *= 0.97; // eksponentiell avklinging
        }

        self.resource_flux = clamp(
            self.global_coherence * 0.6
                + (1.0 - self.global_entropy) * 0.3
                - self.disturbance_field.abs() * 0.2
                + self.negentropy_pulse * 0.4,
        );
    }
}

fn clamp(x: f64) -> f64 {
    x.max(0.0).min(1.0)
}

fn clamp_signed(x: f64) -> f64 {
    x.max(-1.0).min(1.0)
}
