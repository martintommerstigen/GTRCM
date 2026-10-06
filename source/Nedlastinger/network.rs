use crate::field::Field;
use crate::neuron::Neuron;
use crate::focus::FocusChannel;
use crate::snapshot::SefirotSnapshot;

pub struct SefirotNetwork {
    pub fields: Vec<Field>,
    pub neurons: Vec<Neuron>,
    pub focus: Option<FocusChannel>,
    pub tick_count: u64,
    pub last_births: usize,
    pub last_deaths: usize,
}

impl SefirotNetwork {
    pub fn new() -> Self {
        let mut fields = vec![
            Field::new(0, "Sensorium", 0.9, 0.5, 0.8),
            Field::new(1, "Pattern", 0.6, 0.7, 0.5),
            Field::new(2, "Memory", 0.3, 0.9, 0.1),
            Field::new(3, "Valence", 0.7, 0.6, 0.6),
            Field::new(4, "Intention", 0.5, 0.8, 0.4),
            Field::new(5, "Action", 0.8, 0.6, 0.7),
            Field::new(6, "Coherence", 0.4, 0.95, 0.2),
        ];

        let wiring = vec![
            (0, vec![1, 3]), (1, vec![2, 3]), (2, vec![4, 6]),
            (3, vec![4]), (4, vec![5, 6]), (5, vec![0]), (6, vec![1, 4]),
        ];

        for (src, dests) in wiring {
            for dest in &dests {
                fields[src].outputs.push(*dest);
                fields[*dest].inputs.push(src);
            }
        }

        Self {
            fields,
            neurons: Vec::new(),
            focus: None,
            tick_count: 0,
            last_births: 0,
            last_deaths: 0,
        }
    }

    pub fn add_neuron(&mut self, weights: [f64; 7]) {
        self.neurons.push(Neuron::new(weights));
    }

    pub fn tick(&mut self, dt: f64) {
        self.tick_count += 1;

        let mut next_incoming = vec![0.0; self.fields.len()];
        for i in 0..self.fields.len() {
            let mut incoming_sum = 0.0;
            let inputs = &self.fields[i].inputs;
            for &src in inputs { incoming_sum += self.fields[src].activation; }
            let count = inputs.len().max(1) as f64;
            next_incoming[i] = incoming_sum / count;
        }

        for (i, field) in self.fields.iter_mut().enumerate() {
            field.filter(next_incoming[i], dt);
        }

        if let Some(focus) = &self.focus {
            focus.inject(&mut self.fields);
        }

        // --- NEVROGENESE OG METABOLISME ---
        let mut births = 0;
        let mut offspring = Vec::new();

        for neuron in &mut self.neurons {
            neuron.tick(&self.fields, dt);
            if let Some(child) = neuron.try_reproduce() {
                offspring.push(child);
                births += 1;
            }
        }
        self.neurons.extend(offspring);

        // --- DØD VED ENTROPI ---
        let before = self.neurons.len();
        self.neurons.retain(|n| n.energy > 0.0);
        let mut deaths = before - self.neurons.len();

        // --- BÆREEVNE (Carrying Capacity) ---
        const MAX_NEURONS: usize = 4000;
        if self.neurons.len() > MAX_NEURONS {
            let over_limit = self.neurons.len() - MAX_NEURONS;
            self.neurons.truncate(MAX_NEURONS);
            deaths += over_limit; // Registrerer strukturelt kollaps
        }

        self.last_births = births;
        self.last_deaths = deaths;
    }

    pub fn set_focus(&mut self, target: usize, intensity: f64) { 
        self.focus = Some(FocusChannel::new(target, intensity)); 
    }
    
    pub fn clear_focus(&mut self) { 
        self.focus = None; 
    }

    pub fn take_snapshot(&self) -> SefirotSnapshot {
        let mut activations = [0.0; 7];
        for i in 0..7 { activations[i] = self.fields[i].activation; }

        let total_coh: f64 = self.neurons.iter().map(|n| n.coherence).sum();
        let pop = self.neurons.len();

        SefirotSnapshot {
            tick: self.tick_count,
            field_activations: activations,
            mean_coherence: if pop > 0 { total_coh / (pop as f64) } else { 0.0 },
            population: pop,
            births: self.last_births,
            deaths: self.last_deaths,
        }
    }
}