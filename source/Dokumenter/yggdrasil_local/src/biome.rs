use rand::Rng;

use crate::entity::Entity;

pub struct Biome {

    pub name: &'static str,

    pub ambient_coherence: f64,
    pub resource_flux: f64,
    pub entropy: f64,

    pub base_entropy: f64,

    pub entity_ids: Vec<usize>,

    pub capacity: usize,
}

impl Biome {

    pub fn new(
        name: &'static str,
        ambient: f64,
        flux: f64,
        entropy: f64,
        capacity: usize,
    ) -> Self {

        Self {
            name,
            ambient_coherence: ambient,
            resource_flux: flux,
            entropy,
            base_entropy: entropy,
            entity_ids: Vec::new(),
            capacity,
        }
    }

    pub fn tick_field(&mut self, dt: f64) {

        // liten naturlig feltfluktuasjon
        let mut rng = rand::thread_rng();

        self.ambient_coherence += rng.gen_range(-0.002..0.002) * dt;
        self.ambient_coherence = self.ambient_coherence.clamp(0.0, 1.0);

        // befolkningspress øker entropi
        let pressure = self.entity_ids.len() as f64 / self.capacity as f64;

        self.entropy = self.base_entropy * (1.0 + pressure * 2.0);
    }

    pub fn flux_share(&self) -> f64 {

        if self.entity_ids.is_empty() {
            return 0.0;
        }

        self.resource_flux / self.entity_ids.len() as f64
    }
}