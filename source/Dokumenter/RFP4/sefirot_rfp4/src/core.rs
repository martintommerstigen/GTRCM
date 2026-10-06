use crate::types::{Node, RfpPacketV4};
use std::sync::mpsc;

pub struct Core {

    pub nodes: Vec<Node>,

    freq: f32,
    phase: f32,

    // ----------------------------
    // FELT
    // ----------------------------
    field_energy: f32,
    field_vector: [f32; 6],

    // ----------------------------
    // MINNE
    // ----------------------------
    memory_energy: f32,

    // ----------------------------
    // INTENT (KOGNISJON)
    // ----------------------------
    intent_vector: [f32; 6],
    intent_strength: f32,

    // ----------------------------
    // CHANNELS
    // ----------------------------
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
                nodes: Self::seed(),

                freq: 13.37,
                phase: 0.0,

                field_energy: 0.0,
                field_vector: [0.0; 6],

                memory_energy: 0.0,

                intent_vector: [0.1; 6],
                intent_strength: 1.5,

                net_rx,
                net_tx,
            };

            core.run();
        });
    }

    fn seed() -> Vec<Node> {

        let mut v = Vec::new();

        for i in 0..120 {
            let a = i as f32 * 0.052;

            v.push(Node {
                id: i,
                pos: [a.cos() * 0.2, a.sin() * 0.2],
                vel: [0.0, 0.0],
                coherence: 0.95,
                energy: 1.0,
                vector: [0.5; 6],
            });
        }

        v
    }

    // ----------------------------
    // RESONANS + INTENT
    // ----------------------------
    fn resonance(&self, p: &RfpPacketV4) -> f32 {

        let df = (p.frequency - self.freq).abs();
        let dphi = (p.phase - self.phase).abs();

        let base = (-df * 20.0).exp() * (-dphi * 6.0).exp();

        let mut dot = 0.0;
        for i in 0..6 {
            dot += p.vector[i] * self.intent_vector[i];
        }

        let align = dot.max(0.0);

        base * (1.0 + align * self.intent_strength)
    }

    fn run(&mut self) {

        let dt = 0.016;

        loop {

            // ----------------------------
            // RELASJONERING
            // ----------------------------
            while let Ok(p) = self.net_rx.try_recv() {

                let w = self.resonance(&p);

                // STRUKTUR (høy terskel)
                if w > 0.85 {
                    for n in &mut self.nodes {
                        n.coherence += w * 0.02;
                        n.energy += p.amplitude * w * 0.01;
                    }
                }

                // FELT (alltid)
                self.field_energy += p.amplitude * w * 0.0001;

                // MINNE (veldig sakte)
                self.memory_energy += p.amplitude * w * 0.000001;
            }

            self.tick(dt);

            self.emit();

            std::thread::sleep(std::time::Duration::from_millis(16));
        }
    }

    fn tick(&mut self, dt: f32) {

        let len = self.nodes.len();

        // intern stabilisering
        for i in 0..len {
            for j in 0..len {

                if i == j { continue; }

                let dx = self.nodes[j].pos[0] - self.nodes[i].pos[0];
                let dy = self.nodes[j].pos[1] - self.nodes[i].pos[1];

                let dist = (dx*dx + dy*dy).sqrt() + 0.001;

                let force = 0.001 / dist;

                self.nodes[i].vel[0] += dx * force * dt;
                self.nodes[i].vel[1] += dy * force * dt;
            }
        }

        // felt + minne påvirker
        for n in &mut self.nodes {

            n.energy += self.field_energy * 0.001;
            n.energy += self.memory_energy * 0.0001;

            n.vel[0] += self.field_vector[0] * 0.0001;
            n.vel[1] += self.field_vector[1] * 0.0001;
        }

        // oppdater pos
        for n in &mut self.nodes {

            n.pos[0] += n.vel[0];
            n.pos[1] += n.vel[1];

            n.vel[0] *= 0.98;
            n.vel[1] *= 0.98;

            n.coherence += (1.0 - n.coherence) * 0.005;
        }

        // intent oppdatering
        let mut avg = [0.0; 6];

        for n in &self.nodes {
            for i in 0..6 {
                avg[i] += n.vector[i];
            }
        }

        let l = self.nodes.len() as f32;

        for i in 0..6 {
            avg[i] /= l;
            self.intent_vector[i] += (avg[i] - self.intent_vector[i]) * 0.01;
        }

        // decay
        self.field_energy *= 0.95;
        self.memory_energy *= 0.999;
    }

    fn emit(&self) {

        for n in &self.nodes {

            let p = RfpPacketV4 {
                frequency: self.freq,
                phase: self.phase,
                amplitude: n.energy,
                coherence: n.coherence,
                vector: n.vector,
            };

            let _ = self.net_tx.send(p);
        }
    }
}