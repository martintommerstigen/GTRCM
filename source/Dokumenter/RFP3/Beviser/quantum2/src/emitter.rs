use std::net::UdpSocket;

pub struct QuantumEmitter {
    socket: UdpSocket,
    target: String,
}

impl QuantumEmitter {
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
    // QUANTUM FIELD v2
    // ----------------------------
    pub fn emit_quantum(&self, t: f32) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..400 {

            let a = i as f32 * 0.15;

            // ----------------------------
            // SUPERPOSISJON (to bølger)
            // ----------------------------
            let wave1 = (a + t * 0.03).sin();
            let wave2 = (a * 1.7 - t * 0.025).cos();

            let interference = wave1 * wave2;

            // ----------------------------
            // POSISJON (flytende felt)
            // ----------------------------
            let pos = [
                center[0] + (a + t * 0.01).cos() * 0.25,
                center[1],
                center[2] + (a - t * 0.008).sin() * 0.25,
            ];

            // ----------------------------
            // RETNING (lokal strøm)
            // ----------------------------
            let dir = [
                (a * 2.0 + t * 0.05).cos() * 0.02,
                0.0,
                (a * 2.5 - t * 0.04).sin() * 0.02,
            ];

            // ----------------------------
            // AMPLITUDE = interferens
            // ----------------------------
            let amp = interference.abs();

            // ----------------------------
            // KOLLAPS-MEKANISME
            // ----------------------------
            let mut coh = 0.1; // superposisjon

            // terskelbasert kollaps
            if interference.abs() > 0.85 {
                coh = 0.95;
            }

            self.send(pos, dir, amp, coh);
        }
    }
}