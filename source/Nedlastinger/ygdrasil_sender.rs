//ygdrasil_sender.rs

use std::net::UdpSocket;
use std::thread;
use std::time::Duration;

use relational_core::network::{RelationalHeader, RelationalMessage};
use relational_core::types::RelationalVector;

fn main() {
    let socket = UdpSocket::bind("127.0.0.1:0").unwrap();
    socket.connect("127.0.0.1:4000").unwrap();

    let mut t: f32 = 0.0;

    loop {
        // Her erstattes dette senere av ekte Yggdrasil-projeksjon
        let vector = RelationalVector {
            values: [
                0.7 + 0.1 * t.sin(),
                0.5 + 0.2 * t.cos(),
                0.6,
                0.3,
                0.8,
                0.4,
            ],
        };

        let msg = RelationalMessage {
            header: RelationalHeader {
                node_id: 1,
                coherence: vector.values[0],
            },
            vector,
        };

        let bytes = msg.to_bytes();
        socket.send(&bytes).unwrap();

        t += 0.05;
        thread::sleep(Duration::from_millis(50));
    }
}