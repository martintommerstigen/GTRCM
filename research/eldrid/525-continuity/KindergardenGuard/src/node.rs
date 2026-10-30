use relational_core::network::RelationalMessage;
use relational_core::types::{RelationalVector, REL_DIM};

#[derive(Clone)]
pub struct Node {
    pub id: u64,

    pub msg: RelationalMessage,

    pub is_anchor: bool,
    pub anchor_strength: f32,

    pub d_coherence: f32,
    pub d_energy: f32,
}

impl Node {
    pub fn from_message(msg: RelationalMessage, id: u64) -> Self {
        Self {
            id,
            msg,
            is_anchor: false,
            anchor_strength: 0.0,
            d_coherence: 0.0,
            d_energy: 0.0,
        }
    }

    pub fn anchor(id: u64, coherence: f32, energy: f32, strength: f32) -> Self {
        // ✅ RIKTIG DIMENSJON FRA CORE
        let mut vector = RelationalVector {
            values: [0.0; REL_DIM],
        };

        // DynamicActivity = index 1 (du definerte det selv)
        vector.values[1] = energy;

        let mut msg = RelationalMessage::new(id as u128, vector);

        // GlobalCoherence ligger i header (som du bruker)
        msg.header.coherence = coherence;

        Self {
            id,
            msg,
            is_anchor: true,
            anchor_strength: strength,
            d_coherence: 0.0,
            d_energy: 0.0,
        }
    }

    pub fn apply(&mut self) {
        if self.is_anchor {
            return;
        }

        self.msg.header.coherence += self.d_coherence;
        self.msg.vector.values[1] += self.d_energy;

        self.msg.header.coherence =
            self.msg.header.coherence.clamp(0.0, 1.0);

        self.msg.vector.values[1] =
            self.msg.vector.values[1].clamp(0.0, 1.0);

        self.d_coherence = 0.0;
        self.d_energy = 0.0;
    }
}
