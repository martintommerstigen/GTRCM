use relational_core::network::RelationalMessage;
use relational_core::types::RelationalVector;

use crate::types::Vec3;
use crate::world::World;
use crate::yggdrasil_adapter::project_relational_vector;

#[derive(Clone)]
pub struct NodeSnapshot {
    pub id: u128,
    pub pos: Vec3,
    pub coherence: f64,
    pub energy: f64,
}

pub struct WorldSnapshot {
    pub nodes: Vec<NodeSnapshot>,
}

impl WorldSnapshot {

    pub fn generate_from_world(world: &World) -> Self {

        let mut nodes = Vec::new();

        for biome in &world.room.biomes {
            for e in &biome.entities {

                nodes.push(NodeSnapshot {
                    id: e.id.as_u128(),
                    pos: e.pos,
                    coherence: e.coherence,
                    energy: e.energy,
                });
            }
        }

        Self { nodes }
    }

    pub fn to_network_messages(
        &self,
        world: &World
    ) -> Vec<RelationalMessage> {

        let mut messages = Vec::with_capacity(self.nodes.len());

        // global relational background field
        let global: RelationalVector =
            project_relational_vector(world);

        for node in &self.nodes {

            let mut v = global;

            // lokal relasjonell modulering
            v.values[0] *= node.coherence as f32;
            v.values[1] *= node.energy as f32;
            v.values[3] += (node.pos.x.abs() + node.pos.z.abs()) * 0.00001;

            let msg =
                RelationalMessage::new(
                    node.id,
                    v
                );

            messages.push(msg);
        }

        messages
    }
}
