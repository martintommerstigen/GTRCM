//biome.rs

use crate::math::resonance;
use crate::entity::Entity;
use crate::types::Vec3;
use uuid::Uuid;

#[derive(Clone)]
pub struct Biome {
    pub id: Uuid,
    pub name: &'static str,
    pub original_center: Vec3,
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
    pub fn new(name: &'static str, center: Vec3, ac: f64, ent: f64, flux: f64, stab: f64, leak: f64) -> Self {
        Self {
            id: Uuid::new_v4(),
            name,
            original_center: center,
            ambient_coherence: ac,
            base_entropy: ent,
            resource_flux: flux,
            stability: stab,
            energy_leak: leak,
            field_memory: 0.5,
            neighbors: Vec::new(),
            entities: Vec::new(),
        }
    }

    pub fn mean_coherence(&self) -> f64 {
        if self.entities.is_empty() { return self.ambient_coherence; }
        self.entities.iter().map(|e| e.coherence).sum::<f64>() / self.entities.len() as f64
    }

    pub fn current_center(&self) -> Vec3 {
        if self.entities.is_empty() { return self.original_center; }
        let sum = self.entities.iter().map(|e| e.pos).fold(Vec3::zero(), |a, b| a + b);
        sum * (1.0 / self.entities.len() as f32)
    }

    pub fn population(&self) -> usize { self.entities.len() }

    pub fn effective_entropy(&self) -> f64 {
        (self.base_entropy + (1.0 - self.field_memory) * 0.1).clamp(0.0, 1.0)
    }

    pub fn local_resonance(&self, coherence: f64) -> f64 {
        let tolerance = 0.1 + (1.0 - self.stability) * 0.4;
        resonance(coherence, self.ambient_coherence, tolerance) * self.stability
    }

    pub fn tick_field(&mut self, dt: f64) {
        if self.entities.is_empty() { return; }
        let mean_c = self.mean_coherence();
        self.field_memory += (mean_c - self.field_memory) * 0.01 * dt;
        self.field_memory = self.field_memory.clamp(0.0, 1.0);
        self.stability += (self.field_memory - 0.5) * 0.005 * dt;
        self.stability = self.stability.clamp(0.2, 0.95);
        self.base_entropy += (0.5 - self.stability) * 0.002 * dt;
        self.base_entropy = self.base_entropy.clamp(0.01, 0.5);
    }
}