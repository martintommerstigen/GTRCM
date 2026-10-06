use std::net::UdpSocket;

use relational_core2::perturbation::Perturbation;

use crate::world::World;

pub struct RelationalExporter {
    socket: UdpSocket,
    target: String,
}

impl RelationalExporter {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:0")
            .expect("Failed to bind UDP socket");

        socket.set_nonblocking(true).ok();
        socket.set_broadcast(true).expect("broadcast failed");

        Self {
            socket,
            target: "127.0.0.1:52525".to_string(),
        }
    }

    pub fn emit_world(&self, world: &World) {

        let biome_count = world.biomes.len().max(1) as f32;

        for (biome_index, biome) in world.biomes.iter().enumerate() {

            let b_norm = biome_index as f32 / biome_count;

            for &id in &biome.entity_ids {

                if id >= world.entities.len() {
                    continue;
                }

                let Some(ent) = &world.entities[id] else {
                    continue;
                };

                // ---------------------------
                // POSITION (projeksjon)
                // ---------------------------
                let position = [
                    b_norm,
                    ent.coherence as f32,
                    0.0,
                ];

                // ---------------------------
                // DIRECTION (relasjon)
                // ---------------------------
                let direction = [
                    (ent.coherence - biome.ambient_coherence) as f32,
                    (biome.entropy - biome.base_entropy) as f32,
                    (ent.energy as f32).tanh(),
                ];

                // ---------------------------
                // AMPLITUDE
                // ---------------------------
                let amplitude =
                    (ent.energy as f32).tanh().max(0.0);

                // ---------------------------
                // COHERENCE (alignment)
                // ---------------------------
                let coherence =
                    (1.0 - (ent.coherence - biome.ambient_coherence).abs())
                    .clamp(0.0, 1.0) as f32;

                // ---------------------------
                // ENTROPY
                // ---------------------------
                let entropy =
                    (biome.entropy as f32).clamp(0.0, 1.0);

                let p = Perturbation {
                    position,
                    direction,
                    amplitude,
                    coherence,
                    entropy,
                };

                let bytes = p.to_bytes();

                let _ = self.socket.send_to(&bytes, &self.target);
            }
        }
    }
}