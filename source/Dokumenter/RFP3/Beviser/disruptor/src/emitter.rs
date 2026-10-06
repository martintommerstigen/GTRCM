use std::net::UdpSocket;

pub struct Disruptor {
    socket: UdpSocket,
    target: String,
}

impl Disruptor {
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
    // DISRUPTION FIELD
    // ----------------------------
    pub fn emit_disruption(&self, t: f32) {

        let center = [0.5, 0.5, 0.0];

        for i in 0..250 {

            let angle = i as f32 * 0.13;

            let radius = 0.15 + (t * 0.07).cos() * 0.1;

            let pos = [
                center[0] + angle.cos() * radius,
                center[1],
                center[2] + angle.sin() * radius,
            ];

            // tilfeldig-ish retning (destruktiv)
            let dir = [
                (angle * 3.1 + t * 0.2).cos() * 0.05,
                0.0,
                (angle * 2.7 - t * 0.15).sin() * 0.05,
            ];

            // høy amplitude = sterk påvirkning
            let amp = 0.8;

            // lav coherence = bryter struktur
            let coh = 0.05;

            self.send(pos, dir, amp, coh);
        }
    }
}