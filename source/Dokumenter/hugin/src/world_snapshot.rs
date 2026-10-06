//world_snapshot.rs

use crate::types::Vec3; 
use crate::world::World;

use relational_core::network::{RelationalMessage, RelationalHeader};
use relational_core::types::{RelationalVector, REL_DIM};

#[derive(Clone)]
pub struct NodeSnapshot {
    pub id: u128,
    pub pos: Vec3,
    pub coherence: f32,
    pub energy: f32,
}

pub struct WorldSnapshot {
    pub nodes: Vec<NodeSnapshot>,
}

impl WorldSnapshot {

    pub fn generate_from_world(world: &World) -> Self {

        let mut nodes = Vec::new();

        for (b_idx, biome) in world.room.biomes.iter().enumerate() {

            for (e_idx, ent) in biome.entities.iter().enumerate() {

                nodes.push(
                    NodeSnapshot {

                        id:
                            ((b_idx as u128) << 32)
                            | (e_idx as u128),

                        pos: ent.pos,

                        coherence: ent.coherence as f32,

                        energy: ent.energy as f32,
                    }
                );
            }
        }

        Self { nodes }
    }

    pub fn to_network_messages(&self) -> Vec<RelationalMessage> {

        let mut msgs = Vec::new();

        for n in &self.nodes {

            let mut values = [0.0f32; REL_DIM];

            // relasjonelle dimensjoner
            values[0] = n.coherence;
            values[1] = n.energy;

            // romlige komponenter (normalisert)
            values[2] = (n.pos.x * 0.0001).tanh();
            values[3] = (n.pos.y * 0.0001).tanh();
            values[4] = (n.pos.z * 0.0001).tanh();

            // dynamisk kobling
            values[5] = (n.energy * n.coherence).tanh();

            let vector = RelationalVector { values };

            let extent = vector.estimate_extent();

            msgs.push(

                RelationalMessage {

                    header: RelationalHeader {

                        node_id: n.id,

                        coherence: n.coherence,

                        markov_extent: extent,
                    },

                    vector,
                }
            );
        }

        msgs
    }
}