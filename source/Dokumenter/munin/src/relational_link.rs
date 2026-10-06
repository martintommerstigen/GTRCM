use relational_core::network::{RelationalLink, RelationalMessage};
use relational_core::types::{RelationalVector, REL_DIM};

use crate::types::WorldSnapshot;

pub struct RelationalExporter {
    link: RelationalLink,
}

impl RelationalExporter {
    pub fn new() -> Self {
        Self {
            link: RelationalLink::new(),
        }
    }

    pub fn export_snapshot(&self, snap: &WorldSnapshot) {
        let mut messages = Vec::new();

        for biome in &snap.biomes {
            for ent in &biome.entities {
                let mut vec = [0.0f32; REL_DIM];

                vec[0] = ent.coherence as f32;
                vec[1] = (ent.energy as f32).tanh();

                vec[2] = biome.mean_coherence as f32;
                vec[3] = biome.entropy as f32;

                vec[4] =
                    ent.coherence as f32
                    - biome.mean_coherence as f32;

                vec[5] =
                    ((ent.energy as f32)
                    * (biome.stability as f32))
                    .tanh();

                let vector = RelationalVector { values: vec };

                let msg = RelationalMessage::new(
                    ent.id.as_u128(),
                    vector,
                );

                messages.push(msg);
            }
        }

        self.link.broadcast_nodes(&messages);
    }
}