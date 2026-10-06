use crate::types::Node;

pub struct Core {
    pub nodes: Vec<Node>,
}

impl Core {

    pub fn new() -> Self {
        Self { nodes: Self::seed() }
    }

    pub fn reset(&mut self) {
        self.nodes = Self::seed();
    }

    fn seed() -> Vec<Node> {

        let mut nodes = Vec::new();

        for i in 0..120 {

            let angle = i as f32 * 0.052;

            nodes.push(Node {
                id: i,
                pos: [angle.cos() * 0.2, angle.sin() * 0.2],
                vel: [0.0, 0.0],
                coherence: 0.95,
                energy: 1.0,
            });
        }

        nodes
    }

    // ----------------------------
    // DYNAMIKK
    // ----------------------------

    pub fn tick(&mut self, dt: f32) {

        let len = self.nodes.len();

        for i in 0..len {
            for j in 0..len {

                if i == j { continue; }

                let dx = self.nodes[j].pos[0] - self.nodes[i].pos[0];
                let dy = self.nodes[j].pos[1] - self.nodes[i].pos[1];

                let dist = (dx*dx + dy*dy).sqrt() + 0.001;

                // 🔥 ATTRAKSJON + REPULSJON
                let force = (0.002 / dist) - (0.001 / (dist * dist));

                self.nodes[i].vel[0] += dx * force * dt;
                self.nodes[i].vel[1] += dy * force * dt;
            }
        }

        for n in &mut self.nodes {

            n.pos[0] += n.vel[0];
            n.pos[1] += n.vel[1];

            n.vel[0] *= 0.98;
            n.vel[1] *= 0.98;

            n.coherence += (1.0 - n.coherence) * 0.01;
        }
    }

    // ----------------------------
    // COLLIDER
    // ----------------------------

    pub fn inject_collider_pulse(&mut self, center: [f32;2], strength: f32, radius: f32) {

        for n in &mut self.nodes {

            let dx = n.pos[0] - center[0];
            let dy = n.pos[1] - center[1];

            let dist = (dx*dx + dy*dy).sqrt();

            if dist < radius {

                let inv = 1.0 / (dist + 0.01);

                n.energy += strength;

                n.coherence *= 0.02;

                n.vel[0] += dx * inv * strength * 0.3;
                n.vel[1] += dy * inv * strength * 0.3;

                // 🔥 enkel "random" uten rand crate
                let noise_x = ((n.id as f32 * 12.9898).sin() * 43758.5453).fract() - 0.5;
                let noise_y = ((n.id as f32 * 78.233).sin() * 12345.6789).fract() - 0.5;

                n.vel[0] += noise_x * strength * 0.1;
                n.vel[1] += noise_y * strength * 0.1;
            }
        }
    }

    // ----------------------------
    // METRICS
    // ----------------------------

    pub fn global_coherence(&self) -> f32 {
        let sum: f32 = self.nodes.iter().map(|n| n.coherence).sum();
        sum / self.nodes.len() as f32
    }

    pub fn count_clusters(&self) -> usize {

        let threshold = 0.05;
        let mut visited = vec![false; self.nodes.len()];
        let mut clusters = 0;

        for i in 0..self.nodes.len() {

            if visited[i] { continue; }

            clusters += 1;

            let mut stack = vec![i];
            visited[i] = true;

            while let Some(idx) = stack.pop() {

                for j in 0..self.nodes.len() {

                    if visited[j] { continue; }

                    let dx = self.nodes[j].pos[0] - self.nodes[idx].pos[0];
                    let dy = self.nodes[j].pos[1] - self.nodes[idx].pos[1];

                    let dist = (dx*dx + dy*dy).sqrt();

                    if dist < threshold {
                        visited[j] = true;
                        stack.push(j);
                    }
                }
            }
        }

        clusters
    }

    // 👉 kompatibel med experiment.rs
    pub fn metrics(&self) -> (f32, f32, usize) {
        (
            self.global_coherence(),
            self.nodes.iter().map(|n| n.energy).sum::<f32>() / self.nodes.len() as f32,
            self.count_clusters()
        )
    }
}