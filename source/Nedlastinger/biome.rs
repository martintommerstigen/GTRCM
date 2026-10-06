// biome.rs

use crate::math::resonance;
use crate::entity::Entity;

#[derive(Clone)]
pub struct Biome {
    pub name: &'static str,
    pub ambient_coherence: f64,
    pub base_entropy: f64,
    pub resource_flux: f64,
    pub stability: f64,
    pub energy_leak: f64,

    pub field_memory: f64,
    pub neighbors: Vec<usize>,
    pub entities: Vec<Entity>,
}

impl Biome {
    pub fn new(
        name: &'static str,
        ambient_coherence: f64,
        base_entropy: f64,
        resource_flux: f64,
        stability: f64,
        energy_leak: f64,
    ) -> Self {
        Self {
            name,
            ambient_coherence,
            base_entropy,
            resource_flux,
            stability,
            energy_leak,
            field_memory: 0.5,
            neighbors: Vec::new(),
            entities: Vec::new(),
        }
    }

    pub fn population(&self) -> usize {
        self.entities.len()
    }

    pub fn crowding(&self) -> f64 {
        let pop = self.population() as f64;
        1.0 / (1.0 + pop / 200.0)
    }

    pub fn effective_flux(&self) -> f64 {
        self.resource_flux * self.crowding()
    }

    pub fn effective_entropy(&self) -> f64 {
        (self.base_entropy + (1.0 - self.field_memory) * 0.1).clamp(0.0, 1.0)
    }

    pub fn local_resonance(&self, coherence: f64) -> f64 {
        // Toleranse avhenger av stability: stabile systemer er mer kresne
        let tolerance = 0.1 + (1.0 - self.stability) * 0.4;
        resonance(coherence, self.ambient_coherence, tolerance) * self.stability
    }

    pub fn tick_field(&mut self, dt: f64) {
        if self.entities.is_empty() {
            return;
        }

        let mean_c: f64 =
            self.entities.iter().map(|e| e.coherence).sum::<f64>() / self.entities.len() as f64;

        self.field_memory += (mean_c - self.field_memory) * 0.01 * dt;
        self.field_memory = self.field_memory.clamp(0.0, 1.0);

        // Perfekt stabilitet er en myte; systemer som blir for stabile blir skjøre
        self.stability += (self.field_memory - 0.5) * 0.005 * dt;
        self.stability = self.stability.clamp(0.2, 0.95);

        self.base_entropy += (0.5 - self.stability) * 0.002 * dt;
        self.base_entropy = self.base_entropy.clamp(0.01, 0.5);
    }
}