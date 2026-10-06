use uuid::Uuid;
use crate::entity::Entity;

pub struct Room {
    pub id: Uuid,
    pub ambient_coherence: f64,
    pub ambient_entropy: f64,
    pub base_entropy: f64,       // Kosmisk støy
    pub field_stability: f64,    // Dybden på dalen (0.0 = gass, 1.0 = materie)
    pub field_coupling: f64,     // Hvor lett rommet terraformes
    pub resource_flux: f64,      // Energikilde
    pub connected_rooms: Vec<Uuid>, 
    pub entities: Vec<Entity>,
}

impl Room {
    pub fn new(base_entropy: f64, resource_flux: f64, field_coupling: f64) -> Self {
        Self {
            id: Uuid::new_v4(),
            ambient_coherence: 0.5,
            ambient_entropy: base_entropy,
            base_entropy,
            field_stability: 0.0,
            field_coupling,
            resource_flux,
            connected_rooms: Vec::new(),
            entities: Vec::new(),
        }
    }

    /// Terraforming: Entitetene graver sine egne potensialbrønner i rommet
    pub fn update_field_memory(&mut self, dt: f64) {
        if self.entities.is_empty() {
            // Uten entiteter forfaller rommet til kaos
            self.field_stability = (self.field_stability - 0.05 * dt).max(0.0);
            self.ambient_entropy = self.base_entropy;
            return;
        }

        let sum_coherence: f64 = self.entities.iter().map(|e| e.coherence).sum();
        let mean_coherence = sum_coherence / self.entities.len() as f64;
        let delta = (mean_coherence - self.ambient_coherence).abs();

        // Hvis gruppen er enig (liten delta), vokser felt-stabiliteten
        if delta < 0.02 {
            self.field_stability = (self.field_stability + 0.10 * dt).min(1.0);
        } else {
            self.field_stability = (self.field_stability - 0.20 * dt).max(0.0);
        }

        // Stabil felt fryser ut støyen (Krystallisering)
        self.ambient_entropy = self.base_entropy * (1.0 - (self.field_stability * 0.85));

        // Oppdater rommets koherens (tregere jo mer stabilt rommet er)
        let dynamic_coupling = self.field_coupling * (1.0 - (self.field_stability * 0.95));
        self.ambient_coherence = self.ambient_coherence * (1.0 - dynamic_coupling) 
                               + mean_coherence * dynamic_coupling;
    }
}