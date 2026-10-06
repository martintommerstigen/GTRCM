use std::net::UdpSocket;

use relational_core::network::{RelationalHeader, RelationalMessage};
use relational_core::types::{RelationalVector, REL_DIM};

use crate::types::{WorldSnapshot, BiomeObservation};

pub struct RelationalSender {
    socket: UdpSocket,
    universe_id: u128,
}

impl RelationalSender {
    pub fn new(universe_id: u128, target_addr: &str) -> Self {
        let socket = UdpSocket::bind("127.0.0.1:0").expect("bind UDP");
        socket
            .connect(target_addr)
            .expect("connect to hugin listener");

        Self { socket, universe_id }
    }

    /// Sender én relasjonell node per biome i snapshotet.
    pub fn send_full(&self, snapshot: &WorldSnapshot) {
        for (i, biome) in snapshot.biomes.iter().enumerate() {
            let vector = project_biome_vector(biome);

            // Stabil ID: univers + biome-indeks
            let node_id = (self.universe_id << 32) | (i as u128);

            let msg = RelationalMessage {
                header: RelationalHeader {
                    node_id,
                    coherence: vector.values[0],
                },
                vector,
            };

            let bytes = msg.to_bytes();
            let _ = self.socket.send(&bytes);
        }
    }
}

fn project_biome_vector(b: &BiomeObservation) -> RelationalVector {
    // 0: Lokal koherens
    let coherence = b.mean_coherence as f32;

    // 1: Aktivitet: populasjon normalisert
    let activity = (b.population as f32 / 500.0).min(1.0);

    // 2: Strukturell spenning: entropi som konflikt/ustabilitet
    let tension = (b.entropy as f32).clamp(0.0, 1.0);

    // 3: Entropisk variabilitet (samme proxy foreløpig)
    let entropy = tension;

    // 4: Kompleksitet: hvor “fullt” biomet er
    let complexity = (b.population as f32 / 1000.0).clamp(0.0, 1.0);

    // 5: Plastisitet: invertert stabilitet
    let plasticity = (1.0 - b.stability as f32).clamp(0.0, 1.0);

    let mut values = [0.0f32; REL_DIM];
    values[0] = coherence;
    values[1] = activity;
    values[2] = tension;
    values[3] = entropy;
    values[4] = complexity;
    values[5] = plasticity;

    RelationalVector { values }
}