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
    // SOURCE → EMIT WAVE FRONT
    // ----------------------------------------
    pub fn emit_source(&self, t: f32) {

        let origin_x = 0.2;

        for i in 0..200 {

            let y = 0.3 + (i as f32 / 200.0) * 0.4;

            let wave =
                ((t * 0.05) + y * 25.0).sin();

            let amp = wave.abs();

            let dir = [0.02, 0.0, 0.0];

            let coh = 0.1;

            let pos = [origin_x, 0.5, y];

            self.send(pos, dir, amp, coh);
        }
    }

    // ----------------------------------------
    // DOUBLE SLIT BARRIER
    // ----------------------------------------
    pub fn emit_barrier(&self) {

        let x = 0.45;

        for i in 0..300 {

            let z = 0.2 + (i as f32 / 300.0) * 0.6;

            // to åpninger
            let slit1 = (z > 0.42 && z < 0.48);
            let slit2 = (z > 0.52 && z < 0.58);

            if slit1 || slit2 {
                continue; // åpning
            }

            // blokkering = høy coherence + null retning
            self.send(
                [x, 0.5, z],
                [0.0, 0.0, 0.0],
                0.0,
                1.0
            );
        }
    }

    // ----------------------------------------
    // OPTIONAL OBSERVER (IN SLITS)
    // ----------------------------------------
    pub fn observe_slits(&self) {

        let x = 0.45;

        let slits = [
            0.45, // slit 1
            0.55, // slit 2
        ];

        for &z in &slits {

            self.send(
                [x, 0.5, z],
                [0.0, 0.0, 0.0],
                0.05,
                0.7 // viktig: IKKE 1.0
            );
        }
    }
}