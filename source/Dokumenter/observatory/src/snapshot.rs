use eframe::egui::Vec2;
use yggdrasil::types::{WorldSnapshot as CoreSnapshot};

#[derive(Clone)]
pub struct EntityVisual{
    pub coherence:f32,
    pub energy:f32,
}

#[derive(Clone)]
pub struct NodeSnapshot{
    pub name:String,
    pub position:Vec2,
    pub mean_coherence:f32,
    pub entities:Vec<EntityVisual>,
}

pub struct WorldSnapshot{
    pub nodes:Vec<NodeSnapshot>
}

impl WorldSnapshot{

    pub fn from_world(world:&yggdrasil::world::World)->Self{

        let core: CoreSnapshot = world.room.observe();

        let mut nodes=Vec::new();

        for b in core.biomes{

            let ents=b.entities.into_iter().map(|e|{
                EntityVisual{
                    coherence:e.coherence as f32,
                    energy:e.energy as f32
                }
            }).collect();

            nodes.push(NodeSnapshot{

                name:b.name.to_string(),

                position:Vec2::new(
                    b.stability as f32,
                    b.entropy as f32
                ),

                mean_coherence:b.mean_coherence as f32,

                entities:ents
            });
        }

        Self{nodes}
    }

}