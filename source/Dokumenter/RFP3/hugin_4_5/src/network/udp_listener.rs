use std::net::UdpSocket;

#[derive(Clone, Copy, Debug)]
pub struct Perturbation {
    pub pos: [f32; 3],
    pub dir: [f32; 3],
    pub amp: f32,
    pub coh: f32,
}

pub struct UdpListener {
    socket: UdpSocket,
}

impl UdpListener {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:52525")
            .expect("Failed to bind UDP");

        socket.set_nonblocking(true).ok();

        println!("🧠 Hugin listening on 52525");

        Self { socket }
    }

    pub fn read_packets(&self) -> Vec<Perturbation> {
        let mut buf = [0u8; 64];
        let mut out = Vec::new();

        while let Ok((len, _)) = self.socket.recv_from(&mut buf) {
            if len >= 32 {
                let floats: &[f32] = unsafe {
                    std::slice::from_raw_parts(buf.as_ptr() as *const f32, 8)
                };

                out.push(Perturbation {
                    pos: [floats[0], floats[1], floats[2]],
                    dir: [floats[3], floats[4], floats[5]],
                    amp: floats[6],
                    coh: floats[7],
                });
            }
        }

        out
    }
}