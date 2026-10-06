use rand::Rng;
use crate::world::World;

#[derive(Clone, Debug)]
pub struct Entity {
    pub coherence: f64,
    pub entropy: f64,
    pub energy: f64,
    pub stability: f64,
}

impl Entity {
    pub fn new() -> Self {
        let mut rng = rand::thread_rng();
        Self {
            coherence: rng.gen_range(0.3..0.7),
            entropy: rng.gen_range(0.3..0.7),
            energy: rng.gen_range(0.3..0.7),
            stability: 0.5,
        }
    }

    pub fn tick(&mut self, world: &World, dt: f64) {
        let mut rng = rand::thread_rng();
        let noise: f64 = rng.gen_range(-0.015..0.015);

        // Sikre rimelig domene fra verden
        let world_coherence = world.global_coherence.clamp(0.0, 1.0);
        let world_entropy = world.global_entropy.clamp(0.0, 1.0);
        let resource_flux = world.resource_flux.max(0.0);

        // 1. Adaptiv plastisitet (begrenset til [0,1])
        let plasticity = (1.0 - self.energy).clamp(0.0, 1.0);

        // 2. Koherensdynamikk
        let reaction = self.coherence * (self.energy - 0.45);
        let diffusion =
            (world_coherence - self.coherence) * (0.08 + 0.22 * plasticity);
        let disturbance = noise * world_entropy * 0.25;

        let d_coherence = (reaction + diffusion + disturbance) * dt;
        self.coherence = soft_sat(self.coherence + d_coherence, 3.5);

        // 3. Entropi (dempet respons mot koherens + støy)
        let target_entropy = (1.0 - self.coherence + noise * 0.2).clamp(0.0, 1.0);
        self.entropy = soft_sat(
            self.entropy * 0.9 + target_entropy * 0.1,
            3.0,
        );

        // 4. Energidynamikk
        let harvest =
            resource_flux * self.coherence * (0.12 + 0.18 * plasticity);

        let maintenance = self.coherence.powf(2.2) * 0.07;

        let baseline_regen = 0.015 * (1.0 - self.energy).clamp(0.0, 1.0);

        let d_energy = (harvest + baseline_regen - maintenance) * dt * 8.0;
        self.energy = soft_sat(self.energy + d_energy, 3.0);

        // 5. Stabilitet (langsom historisk treghet)
        self.stability = 0.96 * self.stability + 0.04 * self.coherence;

        // 6. Myk kollapsmekanisme ved lav energi
        if self.energy < 0.05 {
            self.coherence *= 0.995;
        }
    }
}

// Myk metning – logistisk lignende uten brutal clamp
fn soft_sat(x: f64, k: f64) -> f64 {
    let x = x.max(0.0);
    let y = x / (1.0 + (x / k));
    y.clamp(0.0, 1.0)
}
