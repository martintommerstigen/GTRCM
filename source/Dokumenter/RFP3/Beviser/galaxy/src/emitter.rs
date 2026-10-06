use std::net::UdpSocket;

pub struct GalaxyEmitter {
    socket: UdpSocket,
    target: String,
}

impl GalaxyEmitter {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:0").unwrap();
        socket.set_broadcast(true).ok();

        Self {
            socket,
            target: "127.0.0.1:52525".to_string(),
        }
    }

    fn send(&self, pos: [f32;3], dir: [f32;3], amp: f32, coh: f32) {
        let mut buf = [0u8; 32];
        let mut o = 0;

        let write = |buf: &mut [u8], o: &mut usize, v: f32| {
            buf[*o..*o+4].copy_from_slice(&v.to_le_bytes());
            *o += 4;
        };

        for v in pos { write(&mut buf, &mut o, v); }
        for v in dir { write(&mut buf, &mut o, v); }

        write(&mut buf, &mut o, amp);
        write(&mut buf, &mut o, coh);

        let _ = self.socket.send_to(&buf, &self.target);
    }

    // ----------------------------
    // GALAXY FIELD
    // ----------------------------
    pub fn emit_galaxy(&self, t: f32) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..400 {

            let angle = i as f32 * 0.15 + t * 0.01;

            // spiral radius
            let radius = 0.05 + (i as f32 * 0.0008);

            let pos = [
                center[0] + angle.cos() * radius,
                center[1],
                center[2] + angle.sin() * radius,
            ];

            let dx = center[0] - pos[0];
            let dz = center[2] - pos[2];

            let dist = (dx*dx + dz*dz).sqrt() + 0.0001;
            let inv = 1.0 / (dist * dist);

            // kjerne + rotasjon
            let grav = [
                dx * inv * 0.0015,
                0.0,
                dz * inv * 0.0015,
            ];

            let spin = [
                -dz * inv * 0.001,
                0.0,
                dx * inv * 0.001,
            ];

            // liten radial bølge
            let wave = (t * 0.05 + radius * 10.0).sin() * 0.0005;

            let dir = [
                grav[0] + spin[0] + dx * wave,
                0.0,
                grav[2] + spin[2] + dz * wave,
            ];

            let amp = 0.12;
            let coh = 0.92;

            self.send(pos, dir, amp, coh);
        }
    }
}