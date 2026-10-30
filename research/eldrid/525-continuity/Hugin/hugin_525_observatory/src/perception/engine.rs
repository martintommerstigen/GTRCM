#![allow(dead_code)]

use std::collections::{HashMap, hash_map::DefaultHasher};
use std::hash::{Hash, Hasher};
use std::net::SocketAddr;
use std::time::Instant;

use crate::network::udp_listener::Perturbation;
use crate::simulation::field_layout::FieldLayout;

use super::spatial_grid::SpatialGrid;

#[derive(Clone)]
pub struct PerceivedNode {
    pub id: u128,
    pub coherence: f32,
    pub tension: f32,
    pub energy: f32,
    pub vector: [f32; 6],
    pub estimated_pos: [f32; 3],
    pub velocity: [f32; 3],
    pub saliency: f32,
    pub last_seen: Instant,
    pub gpu_index: usize,
}

pub struct PerceptionEngine {
    nodes: HashMap<u128, PerceivedNode>,
    grid: SpatialGrid,
    gpu_roster: Vec<Option<u128>>,
    max_capacity: usize,
}

impl PerceptionEngine {
    pub fn new() -> Self {
        let max_capacity = 5000;
        Self {
            nodes: HashMap::new(),
            grid: SpatialGrid::new(500.0),
            gpu_roster: vec![None; max_capacity],
            max_capacity,
        }
    }

    fn allocate_gpu_index(&mut self, id: u128) -> Option<usize> {
        for i in 0..self.max_capacity {
            if self.gpu_roster[i].is_none() {
                self.gpu_roster[i] = Some(id);
                return Some(i);
            }
        }
        None
    }

    // 🔥 RFP v3 → Perception
    pub fn process(
        &mut self,
        perturbations: Vec<Perturbation>,
        dt: f32,
    ) -> Vec<PerceivedNode> {

        let safe_dt = if dt > 0.0001 { dt } else { 0.0001 };
        let now = Instant::now();

        // ------------------------------------------------
        // Cleanup
        // ------------------------------------------------
        let mut dead_ids = Vec::new();
        for (id, node) in &self.nodes {
            if now.duration_since(node.last_seen).as_secs_f32() > 2.0 {
                dead_ids.push(*id);
                if node.gpu_index < self.max_capacity {
                    self.gpu_roster[node.gpu_index] = None;
                }
            }
        }

        for id in dead_ids {
            self.nodes.remove(&id);
        }

        // ------------------------------------------------
        // 🔥 RFP v3: ingen ekte ID → vi lager lokal hash
        // ------------------------------------------------
        for p in perturbations {

            // Stable for this transport session even while packet contents change.
            // It is NOT a globally meaningful identity of the emitting Core.
            let id = Self::session_key(p.source);

            let mut needs_alloc = false;
            if !self.nodes.contains_key(&id) {
                needs_alloc = true;
            }

            let mut gpu_idx = 0;

            if needs_alloc {
                if let Some(idx) = self.allocate_gpu_index(id) {
                    gpu_idx = idx;
                } else {
                    continue;
                }
            }

            let node = self.nodes.entry(id).or_insert_with(|| {

                let vector = [
                    p.dir[0],
                    p.amp,
                    p.coh,
                    p.dir[1],
                    p.dir[2],
                    0.0,
                ];

                let pos = FieldLayout::embed(id, &vector);

                PerceivedNode {
                    id,
                    coherence: p.coh,
                    tension: p.coh,
                    energy: p.amp,
                    vector,
                    estimated_pos: pos,
                    velocity: [0.0; 3],
                    saliency: 0.0,
                    last_seen: now,
                    gpu_index: gpu_idx,
                }
            });

            node.last_seen = now;

            // The old version only initialized vector/coherence once:
            // subsequent expressions from the same source were not reflected.
            node.vector = [
                p.dir[0], p.amp, p.coh, p.dir[1], p.dir[2], 0.0
            ];
            node.coherence = p.coh;
            node.tension = p.coh;
            node.energy = p.amp;

            let target = FieldLayout::embed(node.id, &node.vector);

            // 🔥 samme dynamikk som før
            for i in 0..3 {
                let err = target[i] - node.estimated_pos[i];
                node.velocity[i] += err * 0.2 / safe_dt;
                node.estimated_pos[i] += node.velocity[i] * safe_dt;
            }

            node.saliency =
                node.coherence *
                node.tension *
                node.energy;
        }

        self.nodes.values().cloned().collect()
    }

    /// Ephemeral observation-session key, not a claim about ontological identity.
    fn session_key(source: SocketAddr) -> u128 {
        let mut hasher = DefaultHasher::new();
        source.hash(&mut hasher);
        u128::from(hasher.finish())
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::net::{IpAddr, Ipv4Addr, SocketAddr};
    #[test]
    fn a_source_updates_the_same_observed_node() {
        let mut engine = PerceptionEngine::new();
        let source = SocketAddr::new(IpAddr::V4(Ipv4Addr::LOCALHOST), 50200);
        let first = Perturbation {
            pos: [0.0, 1.0, 0.0], dir: [1.0, 0.0, 0.0],
            amp: 0.25, coh: 0.4, source,
        };
        let a = engine.process(vec![first], 0.05);
        assert_eq!(a.len(), 1);
        let second = Perturbation {
            pos: [0.5, 0.5, 0.0], dir: [0.0, 1.0, 0.0],
            amp: 0.8, coh: 0.9, source,
        };
        let b = engine.process(vec![second], 0.05);
        assert_eq!(b.len(), 1);
        assert_eq!(a[0].id, b[0].id);
        assert!((b[0].coherence - 0.9).abs() < 1e-5);
        assert!((b[0].energy - 0.8).abs() < 1e-5);
    }

    #[test]
    fn session_key_stays_stable_while_contents_change() {
        let a = SocketAddr::new(IpAddr::V4(Ipv4Addr::LOCALHOST), 50200);
        let b = SocketAddr::new(IpAddr::V4(Ipv4Addr::LOCALHOST), 50201);
        assert_eq!(PerceptionEngine::session_key(a), PerceptionEngine::session_key(a));
        assert_ne!(PerceptionEngine::session_key(a), PerceptionEngine::session_key(b));
    }
}
