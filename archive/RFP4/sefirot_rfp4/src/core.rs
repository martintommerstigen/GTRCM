use crate::types::RfpPacketV4;
use std::sync::mpsc;

pub struct Core {

    node_id: u128,

    freq: f32,
    phase: f32,

    energy: f32,

    net_rx: mpsc::Receiver<RfpPacketV4>,
    net_tx: mpsc::Sender<RfpPacketV4>,
}

impl Core {

    pub fn spawn(
        net_rx: mpsc::Receiver<RfpPacketV4>,
        net_tx: mpsc::Sender<RfpPacketV4>,
    ) {

        std::thread::spawn(move || {

            let mut core = Self {
                node_id: rand::random(),

                freq: 13.37,
                phase: 0.0,

                energy: 1.0,

                net_rx,
                net_tx,
            };

            core.run();
        });
    }

    fn run(&mut self) {

        loop {

            // ------------------------
            // RECEIVE
            // ------------------------
            while let Ok(p) = self.net_rx.try_recv() {

                if p.node_id == self.node_id {
                    continue;
                }

                self.energy += p.amplitude * 0.01;
            }

            // ------------------------
            // EMIT
            // ------------------------
            let packet = RfpPacketV4 {
                node_id: self.node_id,
                frequency: self.freq,
                phase: self.phase,
                amplitude: self.energy,
                coherence: 1.0,
                vector: [self.energy; 6],
            };

            let _ = self.net_tx.send(packet);

            self.energy *= 0.999;

            std::thread::sleep(std::time::Duration::from_millis(16));
        }
    }
}