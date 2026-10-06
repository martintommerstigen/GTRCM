use std::net::UdpSocket;

pub struct Attractor {
    socket: UdpSocket,
    target: String,
}

impl Attractor {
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
    // PURE ATTRACTOR FIELD
    // ----------------------------
    pub fn emit_attractor(&self) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..300 {

            let angle = i as f32 * 0.12;
            let radius = 0.25;

            let pos = [
                center[0] + angle.cos() * radius,
                center[1],
                center[2] + angle.sin() * radius,
            ];

            let dx = center[0] - pos[0];
            let dz = center[2] - pos[2];

            let dist = (dx*dx + dz*dz).sqrt() + 0.0001;

            // inverse square
            let inv = 1.0 / (dist * dist);

            // svak og stabil tiltrekning
            let g = 0.0015;

            let dir = [
                dx * inv * g,
                0.0,
                dz * inv * g,
            ];

            // lav amplitude → ingen eksplosjon
            let amp = 0.1;

            // høy coherence → strukturbygging
            let coh = 0.85;

            self.send(pos, dir, amp, coh);
        }
    }
}