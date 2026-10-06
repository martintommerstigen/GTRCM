use eframe::egui::Color32;
use crate::world_snapshot::{WorldSnapshot, NodeSnapshot};
use crate::camera::Vec3;

pub struct VisualEntity {
    pub pos: Vec3,
    pub coherence: f32,
    pub energy: f32,
}

pub struct VisualNode {
    pub name: String,
    pub pos3: Vec3,
    pub radius: f32,
    pub color: Color32,
    pub entities: Vec<VisualEntity>,
}

pub struct FieldLayout {
    pub nodes: Vec<VisualNode>,
}

impl FieldLayout {
    pub fn new() -> Self { Self { nodes: Vec::new() } }

    pub fn rebuild_from_snapshot(&mut self, snapshot: &WorldSnapshot) {
        self.nodes = snapshot.nodes.iter().enumerate().map(|(i, n)| {
            // Biomet plasseres i rommet basert på stabilitet/entropi
            let biome_center = Vec3 { 
                x: n.position.x * 1200.0 - 600.0, 
                y: n.position.y * 1200.0 - 600.0, 
                z: (i as f32 - 2.0) * 400.0 
            };

            let entities = n.entities.iter().map(|e| {
                // Entiteter svermer rundt sitt eget biome-anker
                let id_hash = (e.id.as_u128() % 1000) as f32 / 1000.0;
                let angle = id_hash * std::f32::consts::TAU;
                let radius = 50.0 + (1.0 - e.coherence) * 80.0;

                VisualEntity {
                    pos: Vec3 { 
                        x: biome_center.x + angle.cos() * radius, 
                        y: biome_center.y + angle.sin() * radius, 
                        z: biome_center.z + (id_hash - 0.5) * 100.0
                    },
                    coherence: e.coherence,
                    energy: e.energy,
                }
            }).collect();

            VisualNode {
                name: n.name.clone(),
                pos3: biome_center,
                radius: 120.0, // Det relasjonelle influens-området
                color: Color32::from_rgb(120, 100, 240),
                entities,
            }
        }).collect();
    }

    pub fn step(&mut self, _dt: f32) {}
}