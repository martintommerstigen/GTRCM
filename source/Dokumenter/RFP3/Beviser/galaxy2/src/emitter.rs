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

    // ----------------------------------
    // GALAXY FIELD (quantum → kosmos)
    // ----------------------------------
    pub fn emit_galaxy(&self, t: f32) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..900 {

            let a = i as f32 * 0.07;

            // ----------------------------
            // QUANTUM INTERFERENS (samme prinsipp)
            // ----------------------------
            let wave1 = (a + t * 0.01).sin();
            let wave2 = (a * 1.3 - t * 0.008).cos();

            let interference = wave1 * wave2;

            // ----------------------------
            // RADIAL DISTRIBUSJON
            // ----------------------------
            let r = (i as f32 / 900.0).powf(0.7);

            let pos = [
                center[0] + a.cos() * r,
                center[1],
                center[2] + a.sin() * r,
            ];

            // ----------------------------
            // SVAK SENTRERING (ikke gravitasjon!)
            // ----------------------------
            let dx = center[0] - pos[0];
            let dz = center[2] - pos[2];

            let dist = (dx*dx + dz*dz).sqrt() + 0.0001;

            let pull = 0.0008;

            // ----------------------------
            // ROTASJON (emergent + litt bias)
            // ----------------------------
            let dir = [
                -dz * 0.0015 + dx / dist * pull,
                0.0,
                dx * 0.0015 + dz / dist * pull,
            ];

            // ----------------------------
            // AMPLITUDE
            // ----------------------------
            let amp = interference.abs();

            // ----------------------------
            // KOHERENS (levende kollaps)
            // ----------------------------
            let mut coh = 0.08;

            let collapse = ((interference.abs() - 0.65) * 2.5).max(0.0);

            let pulse = ((t * 0.02 + a).sin() * 0.5 + 0.5);

            coh += collapse * pulse;

            coh = coh.clamp(0.0, 1.0);

            self.send(pos, dir, amp, coh);
        }
    }
}