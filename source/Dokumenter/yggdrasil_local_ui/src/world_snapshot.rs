use eframe::egui::Vec2;
use ygdrasil_local::types::{
    WorldSnapshot as CoreSnapshot,
    BiomeObservation,
    EntityObservation,
};

#[derive(Clone)]
pub struct EntityVisual {
    pub id: uuid::Uuid,
    pub coherence: f32,
    pub energy: f32,
}

#[derive(Clone)]
pub struct NodeSnapshot {
    pub name: String,
    pub position: Vec2,
    pub population: usize,
    pub mean_coherence: f32,
    pub entities: Vec<EntityVisual>,
}

pub struct WorldSnapshot {
    pub tick: u64,
    pub nodes: Vec<NodeSnapshot>,
}

impl WorldSnapshot {

    pub fn from_world(
        world: &ygdrasil_local::world::World,
        tick: u64,
    ) -> Self {

        let core: CoreSnapshot = world.snapshot(tick);

        let mut nodes = Vec::new();

        for b in core.biomes {

            let entities = b.entities
                .into_iter()
                .map(|e| EntityVisual {
                    id: e.id,
                    coherence: e.coherence as f32,
                    energy: e.energy as f32,
                })
                .collect();

            nodes.push(NodeSnapshot {

                name: b.name.to_string(),

                // biome plasseres i relasjonelt rom
                position: Vec2::new(
                    b.stability as f32,
                    b.entropy as f32,
                ),

                population: b.population,

                mean_coherence: b.mean_coherence as f32,

                entities,
            });
        }

        Self {
            tick,
            nodes,
        }
    }
}