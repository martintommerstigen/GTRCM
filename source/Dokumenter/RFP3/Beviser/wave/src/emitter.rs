use std::net::UdpSocket;

pub struct WaveEmitter {
    socket: UdpSocket,
    target: String,
}

impl WaveEmitter {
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
    // WAVE EMISSION
    // ----------------------------
    pub fn emit_wave(&self, t: f32) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..200 {

            let angle = i as f32 * 0.1;

            // ring som pulserer
            let radius = 0.2 + (t * 0.05).sin() * 0.05;

            let pos = [
                center[0] + angle.cos() * radius,
                center[1],
                center[2] + angle.sin() * radius,
            ];

            // retning = utover (transport)
            let dir = [
                angle.cos() * 0.02,
                0.0,
                angle.sin() * 0.02,
            ];

            // amplitude pulserer
            let amp =
                0.2 + (t * 0.1 + angle).sin() * 0.1;

            // lav coherence = ingen binding
            let coh = 0.2;

            self.send(pos, dir, amp, coh);
        }
    }
}