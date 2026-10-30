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
}

impl RelationalField {

    pub fn new(size: usize) -> Self {
        Self {
            cells: vec![FieldCell { value: [0.0; 3] }; size * size],
            size,
            beta: 0.02,
            gamma: 0.001,
        }
    }

    pub fn apply(&mut self, p: &Perturbation) {

        let radius = 0.05;

        for y in 0..self.size {
            for x in 0..self.size {

                let fx = x as f32 / self.size as f32;
                let fy = y as f32 / self.size as f32;

                let dx = fx - p.position[0];
                let dy = fy - p.position[1];

                let dist = (dx*dx + dy*dy).sqrt();

                if dist > radius { continue; }

                let w = 1.0 - dist / radius;

                let idx = y * self.size + x;

                let coherence_factor = p.coherence;
                let entropy_factor = 1.0 - p.entropy;

                let influence = p.amplitude * w * coherence_factor * entropy_factor;

                for i in 0..3 {
                    self.cells[idx].value[i] += p.direction[i] * influence;
                }
            }
        }
    }

    pub fn dissipate(&mut self) {
        for c in &mut self.cells {

            let mag = (c.value[0]*c.value[0]
                + c.value[1]*c.value[1]
                + c.value[2]*c.value[2]).sqrt();

            let loss = (1.0 - mag.min(1.0)) * self.beta;

            for i in 0..3 {
                c.value[i] *= 1.0 - loss;
                c.value[i] *= 1.0 - self.gamma; // baseline decay
            }
        }
    }
}