use std::net::UdpSocket;

pub struct Observer {
    socket: UdpSocket,
    target: String,
}

impl Observer {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:0").unwrap();
        socket.set_broadcast(true).ok();

        Self {
            socket,
            target: "127.0.0.1:52525".to_string(),
        }
    }

    fn send(&self, pos: [f32;3], amp: f32) {

        let mut buf = [0u8; 32];
        let mut o = 0;

        let write = |buf: &mut [u8], o: &mut usize, v: f32| {
            buf[*o..*o+4].copy_from_slice(&v.to_le_bytes());
            *o += 4;
        };

        // position
        for v in pos { write(&mut buf, &mut o, v); }

        // direction = none
        for _ in 0..3 { write(&mut buf, &mut o, 0.0); }

        // amplitude (svak)
        write(&mut buf, &mut o, amp);

        // coherence = maks (måling!)
        write(&mut buf, &mut o, 1.0);

        let _ = self.socket.send_to(&buf, &self.target);
    }

    pub fn observe(&self, t: f32) {

        // roterende observasjonspunkt
        let x = 0.5 + (t * 0.01).cos() * 0.25;
        let z = 0.5 + (t * 0.01).sin() * 0.25;

        let pos = [x, 0.5, z];

        self.send(pos, 0.05);
    }
}