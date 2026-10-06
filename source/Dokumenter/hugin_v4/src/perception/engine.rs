#![allow(dead_code)]

use std::collections::HashMap;
use std::time::Instant;

use relational_core::network::RelationalMessage;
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

    pub fn process(
        &mut self,
        messages: Vec<RelationalMessage>,
        dt: f32,
    ) -> Vec<PerceivedNode> {
        let safe_dt = if dt > 0.0001 { dt } else { 0.0001 };
        let now = Instant::now();

        // 1. Cleanup døde noder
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

        // 2. Prosesser meldinger
        for msg in messages {
            let id = msg.header.node_id;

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
                let pos = FieldLayout::embed(id, &msg.vector.values);

                PerceivedNode {
                    id,
                    coherence: msg.header.coherence,
                    tension: msg.vector.values[2],
                    energy: msg.vector.values[1], // 🔥 FIX
                    vector: msg.vector.values,
                    estimated_pos: pos,
                    velocity: [0.0; 3],
                    saliency: 0.0,
                    last_seen: now,
                    gpu_index: gpu_idx,
                }
            });

            node.last_seen = now;

            let target = FieldLayout::embed(node.id, &node.vector);

            // CPU Kalman-lite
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
}