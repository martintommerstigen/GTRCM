use crate::perturbation::Perturbation;
use crate::types::Scalar;

#[derive(Clone, Copy)]
pub struct FieldCell {
    pub value: [Scalar; 3],
}

pub struct RelationalField {
    pub cells: Vec<FieldCell>,
    pub size: usize,

    pub beta: Scalar,
    pub gamma: Scalar,
    pub radius: Scalar,
}

impl RelationalField {

    pub fn new(size: usize) -> Self {
        Self {
            cells: vec![FieldCell { value: [0.0; 3] }; size * size],
            size,

            beta: 0.02,
            gamma: 0.001,
            radius: 1.5 / size as f32,
        }
    }

    pub fn apply(&mut self, p: &Perturbation) {

        let size_f = self.size as f32;

        let px = p.position[0].clamp(0.0, 1.0);
        let py = p.position[1].clamp(0.0, 1.0);

        let radius = self.radius;
        let base_amp = p.amplitude.max(0.0001);

        for y in 0..self.size {
            for x in 0..self.size {

                let fx = x as f32 / size_f;
                let fy = y as f32 / size_f;

                let dx = fx - px;
                let dy = fy - py;

                let dist = (dx*dx + dy*dy).sqrt();

                if dist > radius {
                    continue;
                }

                let w = (1.0 - (dist / radius)).powf(2.0);

                let idx = y * self.size + x;

                let coherence = p.coherence.clamp(0.0, 1.0);
                let entropy = p.entropy.clamp(0.0, 1.0);
                let entropy_factor = 1.0 - entropy;

                let influence =
                    base_amp *
                    w *
                    coherence *
                    entropy_factor;

                for i in 0..3 {
                    self.cells[idx].value[i] += p.direction[i] * influence;
                }
            }
        }
    }

    // 🔥 NY: diffusion (kritisk)
    fn diffuse(&mut self) {

        let mut next = self.cells.clone();

        let s = self.size;

        for y in 0..s {
            for x in 0..s {

                let idx = y * s + x;

                let mut acc = [0.0; 3];
                let mut count = 0.0;

                for dy in -1i32..=1 {
                    for dx in -1i32..=1 {

                        let nx = x as i32 + dx;
                        let ny = y as i32 + dy;

                        if nx < 0 || ny < 0 || nx >= s as i32 || ny >= s as i32 {
                            continue;
                        }

                        let nidx = (ny as usize) * s + (nx as usize);

                        for i in 0..3 {
                            acc[i] += self.cells[nidx].value[i];
                        }

                        count += 1.0;
                    }
                }

                for i in 0..3 {
                    next[idx].value[i] = acc[i] / count;
                }
            }
        }

        self.cells = next;
    }

    pub fn dissipate(&mut self) {

        // 🔥 først spredning
        self.diffuse();

        // så demping
        for c in &mut self.cells {

            let mag = (
                c.value[0]*c.value[0] +
                c.value[1]*c.value[1] +
                c.value[2]*c.value[2]
            ).sqrt();

            let loss = self.beta * mag.min(1.0);

            for i in 0..3 {
                c.value[i] *= 1.0 - loss;
                c.value[i] *= 1.0 - self.gamma;
            }
        }
    }
}