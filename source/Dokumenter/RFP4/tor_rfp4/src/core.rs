use std::net::SocketAddr;
use std::sync::mpsc;
use std::thread;
use std::time::Duration;

use crate::peer::PeerTable;
use crate::types::RfpPacket;

pub struct Core {
    peers: PeerTable,

    freq: f32,
    phase: f32,

    net_rx: mpsc::Receiver<(RfpPacket, SocketAddr)>,
    net_tx: mpsc::Sender<(RfpPacket, Vec<SocketAddr>)>,
}

impl Core {

    pub fn spawn(
        net_rx: mpsc::Receiver<(RfpPacket, SocketAddr)>,
        net_tx: mpsc::Sender<(RfpPacket, Vec<SocketAddr>)>,
    ) {
        thread::spawn(move || {

            let mut core = Self {
                peers: PeerTable::new(),
                freq: 13.37,
                phase: 0.0,
                net_rx,
                net_tx,
            };

            core.run();
        });
    }

    fn run(&mut self) {

        loop {

            // ----------------------------
            // INCOMING
            // ----------------------------

            while let Ok((packet, addr)) = self.net_rx.try_recv() {

                self.peers.update(addr);

                if self.compatible(&packet) {
                    // her kan du legge ekte integrasjon
                }
            }

            // ----------------------------
            // PEER CLEANUP
            // ----------------------------

            self.peers.prune();

            // ----------------------------
            // BROADCAST
            // ----------------------------

            let packet = RfpPacket {
                frequency: self.freq,
                phase: self.phase,
                amplitude: 1.0,
            };

            let peers = self.peers.list();

            if !peers.is_empty() {
                let _ = self.net_tx.send((packet, peers));
            }

            thread::sleep(Duration::from_millis(50));
        }
    }

    fn compatible(&self, p: &RfpPacket) -> bool {
        (p.frequency - self.freq).abs() < 0.5
    }
}