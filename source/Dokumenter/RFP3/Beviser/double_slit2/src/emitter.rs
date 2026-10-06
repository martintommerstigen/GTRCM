use std::net::UdpSocket;

pub struct DoubleSlitEmitter {
    socket: UdpSocket,
    target: String,
}

impl DoubleSlitEmitter {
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

    // ----------------------------------------
    // SOURCE → RENERE BØLGEFRONT
    // ----------------------------------------
    pub fn emit_source(&self, t: f32) {

        let origin_x = 0.2;

        for i in 0..220 {

            let z = 0.3 + (i as f32 / 220.0) * 0.4;

            // 🔥 skarpere interferens
            let wave = ((t * 0.09) + z * 45.0).sin();

            // 🔥 høyere kontrast
            let amp = wave.abs().powf(1.5);

            // 🔥 svakere retning (KRITISK)
            let dir = [0.004, 0.0, 0.0];

            let coh = 0.08;

            let pos = [origin_x, 0.5, z];

            self.send(pos, dir, amp, coh);
        }
    }

    // ----------------------------------------
    // DOUBLE SLIT BARRIER (SMALERE)
    // ----------------------------------------
    pub fn emit_barrier(&self) {

        let x = 0.45;

        for i in 0..320 {

            let z = 0.2 + (i as f32 / 320.0) * 0.6;

            // 🔥 smalere spalter = bedre interferens
            let slit1 = z > 0.445 && z < 0.465;
            let slit2 = z > 0.535 && z < 0.555;

            if slit1 || slit2 {
                continue;
            }

            // blokkering
            self.send(
                [x, 0.5, z],
                [0.0, 0.0, 0.0],
                0.0,
                1.0
            );
        }
    }

    // ----------------------------------------
    // OBSERVER (VALGFRI)
    // ----------------------------------------
    pub fn observe_slits(&self) {

        let x = 0.45;

        let slits = [
            0.455,
            0.545,
        ];

        for &z in &slits {

            self.send(
                [x, 0.5, z],
                [0.0, 0.0, 0.0],
                0.05,
                0.7 // viktig: ikke 1.0
            );
        }
    }
}