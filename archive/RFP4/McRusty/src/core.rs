use std::sync::mpsc;
use std::thread;
use std::time::Duration;

use crate::types::{NodeState, CoreSnapshot, RfpPacketV4};

pub struct CognitiveCore {

    nodes: Vec<NodeState>,
    my_frequency: f32,
    my_phase: f32,

    net_rx: mpsc::Receiver<RfpPacketV4>,
    ui_rx: mpsc::Receiver<(f32, f32)>,

    net_tx: mpsc::Sender<RfpPacketV4>,
    ui_tx: mpsc::Sender<CoreSnapshot>,
}

impl CognitiveCore {

    pub fn spawn(
        net_rx: mpsc::Receiver<RfpPacketV4>,
        ui_rx: mpsc::Receiver<(f32, f32)>,
        net_tx: mpsc::Sender<RfpPacketV4>,
        ui_tx: mpsc::Sender<CoreSnapshot>,
    ) {

        thread::spawn(move || {

            let mut core = Self {
                nodes: Self::seed(),
                my_frequency: 13.37,
                my_phase: 0.0,
                net_rx,
                ui_rx,
                net_tx,
                ui_tx,
            };

            core.run();
        });
    }

    fn seed() -> Vec<NodeState> {

        let mut v = Vec::new();

        for i in 0..400 {

            let angle = i as f32 * 0.1;

            v.push(NodeState {
                id: i,
                pos: [angle.cos(), 0.0, angle.sin()],
                coherence: 0.95,
                energy: 0.5,
                vector: [0.5; 6],
            });
        }

        v
    }

    fn run(&mut self) {

        let dt = 0.016;

        loop {

            // UI input
            while let Ok((f, p)) = self.ui_rx.try_recv() {
                self.my_frequency = f;
                self.my_phase = p;
            }

            // Network input
            while let Ok(packet) = self.net_rx.try_recv() {
                if self.compatible(&packet) {
                    self.integrate(packet);
                }
            }

            self.tick(dt);

            let snap = CoreSnapshot {
                global_coherence: self.global_coherence(),
                nodes: self.nodes.clone(),
            };

            let _ = self.ui_tx.send(snap.clone());

            self.broadcast(&snap);

            thread::sleep(Duration::from_millis(16));
        }
    }

    fn compatible(&self, p: &RfpPacketV4) -> bool {
        (p.frequency - self.my_frequency).abs() < 0.01
    }

    fn integrate(&mut self, p: RfpPacketV4) {

        for n in &mut self.nodes {
            n.energy += p.amplitude * 0.001;
        }
    }

    fn tick(&mut self, dt: f32) {

        let len = self.nodes.len();

        for i in 0..len {
            for j in 0..len {

                if i != j {

                    let dx = self.nodes[j].pos[0] - self.nodes[i].pos[0];
                    let dz = self.nodes[j].pos[2] - self.nodes[i].pos[2];

                    let dist = (dx*dx + dz*dz).sqrt() + 0.001;

                    let force = 0.001 / dist;

                    self.nodes[i].pos[0] += dx * force * dt;
                    self.nodes[i].pos[2] += dz * force * dt;
                }
            }
        }
    }

    fn broadcast(&self, snap: &CoreSnapshot) {

        for n in &snap.nodes {

            let p = RfpPacketV4 {
                frequency: self.my_frequency,
                phase: self.my_phase,
                amplitude: n.energy,
                coherence: n.coherence,
                vector: n.vector,
            };

            let _ = self.net_tx.send(p);
        }
    }

    fn global_coherence(&self) -> f32 {
        let sum: f32 = self.nodes.iter().map(|n| n.coherence).sum();
        sum / self.nodes.len() as f32
    }
}