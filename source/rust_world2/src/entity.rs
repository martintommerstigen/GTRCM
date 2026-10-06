use uuid::Uuid;
use rand::Rng; 
use crate::math::{clamp, resonance};

#[derive(Clone, Debug)]
pub struct Entity {
    pub id: Uuid,
    pub coherence: f64,
    pub energy: f64,
    pub entropy: f64,
    pub integral: f64,
    pub prev_c: f64,
    pub active: bool, // Manifestert i rommet
}

impl Entity {
    pub fn new(id: Uuid, coherence: f64, energy: f64) -> Self {
        Self {
            id,
            coherence,
            energy,
            entropy: 1.0 - coherence.abs(),
            integral: 0.0,
            prev_c: (coherence - 0.5) * 2.0,
            active: true,
        }
    }

    pub fn tick_local(&mut self, ambient_coherence: f64, ambient_entropy: f64, flux: f64, dt: f64) {
        if !self.active {
            return;
        }

        let mut rng = rand::thread_rng();

        let c = (self.coherence - 0.5) * 2.0;
        let ambient_c = (ambient_coherence - 0.5) * 2.0;
        
        let alpha = 1.0 + flux;
        let noise = ambient_entropy * rng.gen_range(-0.1..0.1);
        
        let reaction = (alpha * c) - c.powi(3);
        let diffusion = 0.15 * (ambient_c - c);
        
        let dc = (reaction + diffusion + noise) * dt;
        let c_new = clamp(c + dc, -1.0, 1.0);
        
        self.prev_c = c;
        self.coherence = (c_new / 2.0) + 0.5;
        self.energy = (self.energy * 0.99) + (resonance(self.coherence, ambient_coherence) * 0.01);
    }
}