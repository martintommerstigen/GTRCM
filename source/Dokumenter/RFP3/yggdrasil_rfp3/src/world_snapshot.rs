use crate::types::Vec3;
use crate::world::World;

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
}