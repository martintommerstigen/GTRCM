use eframe::egui::Vec2;
use yggdrasil::types::WorldSnapshot as CoreSnapshot;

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
    pub fn from_world(world: &yggdrasil::world::World) -> Self {
        let core: CoreSnapshot = world.room.observe(world.tick);

        let nodes = core.biomes.iter().map(|b| {
            let entities = b.entities.iter().map(|e| EntityVisual {
                id: e.id,
                coherence: e.coherence as f32,
                energy: e.energy as f32,
            }).collect();

            NodeSnapshot {
                name: b.name.to_string(),
                position: Vec2::new(b.stability as f32, b.entropy as f32),
                population: b.population,
                mean_coherence: b.mean_coherence as f32,
                entities,
            }
        }).collect();

        Self { tick: core.tick, nodes }
    }
}