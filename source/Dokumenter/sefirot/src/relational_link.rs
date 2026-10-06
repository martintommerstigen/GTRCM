use relational_core::network::{RelationalLink, RelationalMessage};
use relational_core::types::{RelationalVector, REL_DIM};

use sefirot::network::SefirotNetwork;

pub struct SefirotLink {
    link: RelationalLink,
}

impl SefirotLink {
    pub fn new() -> Self {
        Self {
            link: RelationalLink::new(),
        }
    }

    pub fn broadcast(&self, net: &SefirotNetwork) {
        let pop = net.neurons.len().max(1) as f64;

        let global_coh =
            net.neurons.iter().map(|n| n.coherence).sum::<f64>() / pop;

        let mean_field =
            net.fields.iter().map(|f| f.activation).sum::<f64>()
                / net.fields.len() as f64;

        let mut tension = 0.0;
        for f in &net.fields {
            let d = f.activation - mean_field;
            tension += d * d;
        }
        tension /= net.fields.len() as f64;

        let mut entropy = 0.0;
        for n in &net.neurons {
            let d = n.coherence - global_coh;
            entropy += d * d;
        }
        entropy /= pop;

        let active_fields =
            net.fields
                .iter()
                .filter(|f| f.activation > 0.1)
                .count() as f32
                / net.fields.len() as f32;

        let mut messages = Vec::new();

        for neuron in &net.neurons {
            let mut values = [0.0f32; REL_DIM];

            values[0] = global_coh as f32;
            values[1] = mean_field as f32;
            values[2] = tension as f32;
            values[3] = entropy as f32;
            values[4] = active_fields;
            values[5] = (1.0 - neuron.coherence) as f32;

            let vector = RelationalVector { values };

            let msg = RelationalMessage::new(
                neuron.id.as_u128(),
                vector,
            );

            messages.push(msg);
        }

        self.link.broadcast_nodes(&messages);
    }
}