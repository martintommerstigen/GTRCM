use std::net::UdpSocket;

pub struct Emitter {
    socket: UdpSocket,
    target: String,
}

impl Emitter {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:0").unwrap();
        socket.set_broadcast(true).ok();

        Self {
            socket,
            target: "127.0.0.1:52525".to_string(),
        }
    }

    fn send(&self, pos: [f32; 3], dir: [f32; 3], amp: f32, coh: f32) {
        let mut buf = [0u8; 32];
        let mut o = 0;

        let write = |buf: &mut [u8], o: &mut usize, v: f32| {
            buf[*o..*o + 4].copy_from_slice(&v.to_le_bytes());
            *o += 4;
        };

        for v in pos {
            write(&mut buf, &mut o, v);
        }
        for v in dir {
            write(&mut buf, &mut o, v);
        }

        write(&mut buf, &mut o, amp);
        write(&mut buf, &mut o, coh);

        let _ = self.socket.send_to(&buf, &self.target);
    }

    // ----------------------------
    // MASS SEED (stabil fysikk)
    // ----------------------------
    pub fn emit_mass(&self, center: [f32; 3], strength: f32) {
        for i in 0..250 {
            let angle = (i as f32) * 0.12;
            let radius = 0.06;

            let pos = [
                center[0] + angle.cos() * radius,
                center[1],
                center[2] + angle.sin() * radius,
            ];

            let dx = center[0] - pos[0];
            let dz = center[2] - pos[2];

            // én konsistent dist
            let dist = (dx * dx + dz * dz).sqrt() + 0.0001;

            let (dir, amp, coh) = if dist < 0.012 {
                // kjerne (ikke singularitet!)
                (
                    [0.0, 0.0, 0.0],
                    strength * 2.0,
                    0.98,
                )
            } else {
                // ----------------------------
                // INVERSE SQUARE (ekte fysikk)
                // ----------------------------
                let inv = 1.0 / (dist * dist);

                // global styrke (tune denne)
                let g = 0.002;

                let dir = [
                    dx * inv * g,
                    0.0,
                    dz * inv * g,
                ];

                // amplitude (energi)
                let amp =
                    strength * (1.0 - dist * 6.0).max(0.0);

                // coherence (struktur)
                let coh =
                    (0.7 + (1.0 - dist * 6.0) * 0.3)
                    .clamp(0.0, 1.0);

                (dir, amp, coh)
            };

            self.send(pos, dir, amp, coh);
        }
    }

    // ----------------------------
    // FORCE PULSE
    // ----------------------------
    pub fn emit_force(
        &self,
        origin: [f32; 3],
        dir: [f32; 3],
        power: f32,
    ) {
        for i in 0..120 {
            let offset = i as f32 * 0.01;

            let pos = [
                origin[0] - dir[0] * offset,
                origin[1],
                origin[2] - dir[2] * offset,
            ];

            self.send(pos, dir, power, 0.015);
        }
    }
}