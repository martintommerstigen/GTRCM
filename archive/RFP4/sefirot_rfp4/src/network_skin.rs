use std::net::{UdpSocket, SocketAddr};
use std::sync::{mpsc, Arc, Mutex};
use std::thread;
use std::collections::HashSet;
use std::time::Duration;

use crate::types::RfpPacketV4;

pub struct NetworkSkin;

impl NetworkSkin {

    pub fn spawn(
        to_core: mpsc::Sender<RfpPacketV4>,
        from_core: mpsc::Receiver<RfpPacketV4>,
    ) {

        let socket = UdpSocket::bind("0.0.0.0:52550")
            .expect("bind failed");

        socket.set_nonblocking(true).unwrap();

        let peers = Arc::new(Mutex::new(HashSet::<SocketAddr>::new()));

        // 🔥 BOOTSTRAP (bytt til din Linux-node)
        {
            let mut p = peers.lock().unwrap();
            p.insert("192.168.68.52:52550".parse().unwrap());
        }

        println!("🌐 RFP4 TORRENT NODE STARTED");

        let sock_in = socket.try_clone().unwrap();
        let sock_out = socket;

        let peers_in = peers.clone();

        // ============================
        // INCOMING
        // ============================
        thread::spawn(move || {

            let mut buf = [0u8; 1024];

            loop {

                if let Ok((len, src)) = sock_in.recv_from(&mut buf) {

                    {
                        let mut p = peers_in.lock().unwrap();
                        p.insert(src);
                    }

                    println!("RX from {}", src);

                    if let Some(packet) = RfpPacketV4::from_bytes(&buf[..len]) {
                        let _ = to_core.send(packet);
                    }
                }
            }
        });

        let peers_out = peers.clone();

        // ============================
        // OUTGOING + HOLE PUNCH
        // ============================
        thread::spawn(move || {

            loop {

                {
                    let peers = peers_out.lock().unwrap();

                    // 🔥 HOLE PUNCH KEEPALIVE
                    for peer in peers.iter() {
                        let _ = sock_out.send_to(&[0u8; 1], peer);
                    }
                }

                if let Ok(packet) = from_core.try_recv() {

                    let bytes = packet.to_bytes();

                    let peers = peers_out.lock().unwrap();

                    for peer in peers.iter() {
                        let _ = sock_out.send_to(&bytes, peer);
                    }
                }

                thread::sleep(Duration::from_millis(50));
            }
        });
    }
}