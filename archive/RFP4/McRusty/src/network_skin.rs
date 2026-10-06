use std::net::UdpSocket;
use std::sync::mpsc;
use std::thread;

use crate::types::RfpPacketV4;

pub struct NetworkSkin;

impl NetworkSkin {

    pub fn spawn(
        to_core: mpsc::Sender<RfpPacketV4>,
        from_core: mpsc::Receiver<RfpPacketV4>,
    ) {

        // 🔥 tilfeldig port
        let socket = UdpSocket::bind("0.0.0.0:0")
            .expect("bind failed");

        socket.set_nonblocking(true).ok();

        println!("Node on {}", socket.local_addr().unwrap());

        let sock_in = socket.try_clone().unwrap();

        // ----------------------------
        // INCOMING
        // ----------------------------

        thread::spawn(move || {

            let mut buf = [0u8; 64];

            loop {
                if let Ok((len, _)) = sock_in.recv_from(&mut buf) {

                    if let Some(packet) = RfpPacketV4::from_bytes(&buf[..len]) {
                        let _ = to_core.send(packet);
                    }
                }
            }
        });

        // ----------------------------
        // OUTGOING
        // ----------------------------

        let target = "127.0.0.1:52550";

        thread::spawn(move || {

            while let Ok(packet) = from_core.recv() {

                let _ = socket.send_to(&packet.to_bytes(), target);
            }
        });
    }
}