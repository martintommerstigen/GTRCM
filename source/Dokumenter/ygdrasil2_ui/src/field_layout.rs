use crate::camera::Vec3;
use crate::world_snapshot::WorldSnapshot;
use std::collections::VecDeque;
use uuid::Uuid;

#[repr(C)]
#[derive(Copy, Clone, bytemuck::Pod, bytemuck::Zeroable)]
pub struct GpuEntity {
    pub pos: Vec3,
    pub coherence: f32,
    pub velocity: Vec3,
    pub energy: f32,
}

pub struct EntityTrail {
    pub points: VecDeque<Vec3>,
}

pub struct EntityMeta {
    pub id: Uuid,
    pub biome: String,
}

pub struct FieldLayout {
    pub entities: Vec<GpuEntity>,
    pub trails: Vec<EntityTrail>,
    pub metadata: Vec<EntityMeta>,
}

impl FieldLayout {
    pub fn new() -> Self {
        Self {
            entities: Vec::new(),
            trails: Vec::new(),
            metadata: Vec::new(),
        }
    }

    /// REN PROJEKSJON: Snapshot → visuell struktur.
    /// Ingen fysikk. Ingen relasjons-integrasjon. Kun observasjon.
    pub fn sync_from_snapshot(&mut self, snapshot: &WorldSnapshot, show_trails: bool) {
        let mut new_entities = Vec::new();
        let mut new_meta = Vec::new();

        for (i, node) in snapshot.nodes.iter().enumerate() {
            // Spre biomer i rommet slik at de danner felt i felt
            let center = Vec3 {
                x: node.position.x * 1000.0 - 500.0,
                y: node.position.y * 1000.0 - 500.0,
                z: (i as f32 - 2.0) * 400.0,
            };

            for (idx, e) in node.entities.iter().enumerate() {
                // Fibonaccispiral rundt biome-senteret
                let r = (idx as f32).sqrt() * 6.0;
                let theta = idx as f32 * 2.39996;

                let pos = Vec3 {
                    x: center.x + r * theta.cos(),
                    y: center.y + r * theta.sin(),
                    z: center.z + (e.coherence - node.mean_coherence) * 150.0,
                };

                new_entities.push(GpuEntity {
                    pos,
                    coherence: e.coherence,
                    velocity: Vec3::zero(),
                    energy: e.energy,
                });

                new_meta.push(EntityMeta {
                    id: e.id,
                    biome: node.name.clone(),
                });

                if show_trails {
                    if self.trails.len() < new_entities.len() {
                        self.trails.push(EntityTrail {
                            points: VecDeque::with_capacity(32),
                        });
                    }
                    let trail = &mut self.trails[new_entities.len() - 1];
                    trail.points.push_back(pos);
                    if trail.points.len() > 32 {
                        trail.points.pop_front();
                    }
                }
            }
        }

        self.entities = new_entities;
        self.metadata = new_meta;

        if !show_trails {
            self.trails.clear();
        }
    }
}