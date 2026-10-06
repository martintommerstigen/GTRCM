use std::net::UdpSocket;

use crate::world_snapshot::WorldSnapshot;
use crate::world::World;
use crate::yggdrasil_adapter::project_relational_vector;

pub struct YggdrasilLink {
    socket: UdpSocket,
    target: String,
}

impl YggdrasilLink {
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

    pub fn broadcast(&self, snapshot: &WorldSnapshot, world: &World) {

        // -----------------------------------
        // GLOBAL RELATIONAL PROJECTION
        // -----------------------------------

        let global = project_relational_vector(world);

        // -----------------------------------
        // EXTREM LAV AMPLITUDE (kritisk)
        // -----------------------------------

        let amplitude = 0.02;

        // -----------------------------------
        // SEND FÅ SIGNALER (ikke alle noder)
        // -----------------------------------

        for (i, node) in snapshot.nodes.iter().enumerate() {

            // sampling — IKKE send alt
            if i % 20 != 0 {
                continue;
            }

            // -----------------------------------
            // POSITION (global projeksjon + lokal offset)
            // -----------------------------------

            let position = [
                global.values[0],                 // coherence
                global.values[1],                 // activity
                (node.pos.y * 0.001) as f32,     // liten lokal variasjon
            ];

            // -----------------------------------
            // DIRECTION (relasjonell gradient)
            // -----------------------------------

            let direction = [
                global.values[2], // tension
                global.values[3], // variability
                global.values[5], // plasticity
            ];

            // -----------------------------------
            // COHERENCE (alignment)
            // -----------------------------------

            let coherence =
                (1.0 - (node.coherence as f32 - global.values[0]).abs())
                .clamp(0.0, 1.0);

            // -----------------------------------
            // 32 BYTE PACK (Hugin format)
            // -----------------------------------

            let mut buf = [0u8; 32];
            let mut o = 0;

            let write = |buf: &mut [u8], o: &mut usize, v: f32| {
                buf[*o..*o+4].copy_from_slice(&v.to_le_bytes());
                *o += 4;
            };

            for v in position { write(&mut buf, &mut o, v); }
            for v in direction { write(&mut buf, &mut o, v); }

            write(&mut buf, &mut o, amplitude);
            write(&mut buf, &mut o, coherence);

            let _ = self.socket.send_to(&buf, &self.target);
        }
    }
}