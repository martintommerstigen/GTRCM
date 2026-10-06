use rand::Rng;
use uuid::Uuid;
use crate::field::Field;

#[derive(Debug, Clone)]
pub struct Neuron {
    pub id: Uuid,
    pub coherence: f64,
    pub energy: f64,
    // Feltposisjon, styrer hvordan nevronet lytter til de 7 feltene
    pub field_weights: [f64; 7], 
}

impl Neuron {
    pub fn new(weights: [f64; 7]) -> Self {
        Self {
            id: Uuid::new_v4(),
            coherence: 0.5, // Starter i Trippelpunktet (Balanse)
            energy: 1.0,
            field_weights: weights,
        }
    }

    pub fn tick(&mut self, fields: &[Field], dt: f64) {
        // 1. Opplev systemet gjennom vekting
        let mut input = 0.0;
        for (i, f) in fields.iter().enumerate() {
            input += f.activation * self.field_weights[i];
        }

        // 2. Reaksjon-diffusjon (GTRCM faseovergang)
        let c = (self.coherence - 0.5) * 2.0; // Map til [-1, 1] for kubisk dynamikk
        
        // Kubisk reaksjon: c_new = c + (input - c^3) * dt
        let reaction = input - c.powi(3);
        let dc = reaction * dt;
        
        let c_new = (c + dc).clamp(-1.0, 1.0);
        self.coherence = (c_new / 2.0) + 0.5; // Map tilbake til [0, 1]

        // 3. Energi = Resonans med systemet
        // Jo nærmere koherensen er input-signalet, jo mindre friksjon (mer resonans)
        let resonance = 1.0 - (self.coherence - input).abs();
        
        // Entropisk tap: -0.002. Resonans-inntekt: opptil +0.01
        self.energy = (self.energy + resonance * 0.01 - 0.002).max(0.0);
    }

    pub fn try_reproduce(&mut self) -> Option<Neuron> {
        let reproduction_threshold = 2.5; 
        
        if self.energy > reproduction_threshold {
            // Termodynamisk bevaring: Mor deler energien sin med datter-cellen
            self.energy /= 2.0; 
            
            let mut child_weights = self.field_weights;
            let mut rng = rand::thread_rng();
            
            // Mutasjonsvandring i relasjonsrommet
            for w in &mut child_weights {
                *w = (*w + rng.gen_range(-0.05..0.05)).clamp(0.0, 1.0);
            }
            
            let mut child = Neuron::new(child_weights);
            child.energy = self.energy;
            child.coherence = self.coherence; // Arver fase/moment
            
            return Some(child);
        }
        None
    }
}