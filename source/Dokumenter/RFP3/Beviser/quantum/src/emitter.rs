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
    // QUANTUM FIELD
    // ----------------------------
    pub fn emit_quantum(&self, t: f32) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..300 {

            let a = i as f32 * 0.2;

            let pos = [
                center[0] + (a + t * 0.02).cos() * 0.2,
                center[1],
                center[2] + (a - t * 0.015).sin() * 0.2,
            ];

            // to overlappende bølger
            let dir = [
                (a * 2.0 + t * 0.1).cos() * 0.03,
                0.0,
                (a * 3.0 - t * 0.1).sin() * 0.03,
            ];

            // interferens i amplitude
            let amp =
                ((a + t * 0.2).sin() * (a * 1.7).cos()).abs();

            // lav coherence → superposisjon
            let mut coh = 0.15;

            // tilfeldig “kollaps”
            if (t as i32 + i as i32) % 97 == 0 {
                coh = 0.95;
            }

            self.send(pos, dir, amp, coh);
        }
    }
}