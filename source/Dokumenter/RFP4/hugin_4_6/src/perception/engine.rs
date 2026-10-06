use relational_core2::perturbation::Perturbation;
use relational_core2::field::RelationalField;

use std::time::Instant;

#[derive(Clone, Debug)]
pub struct VisibleNode {
    pub pos: [f32; 3],
    pub energy: f32,
    pub coherence: f32,
    pub tension: f32,
}

pub struct PerceptionEngine {
    field: RelationalField,
    size: usize,

    pub last_node_count: usize,
    pub last_avg_energy: f32,
    pub last_max_energy: f32,

    last_print: Instant,
}

impl PerceptionEngine {

    pub fn new() -> Self {

        let size = 16;

        Self {
            field: RelationalField::new(size),
            size,

            last_node_count: 0,
            last_avg_energy: 0.0,
            last_max_energy: 0.0,

            last_print: Instant::now(),
        }
    }

    pub fn field_cell_count(&self) -> usize {
        self.field.cells.len()
    }

    pub fn process(
        &mut self,
        perturbations: Vec<Perturbation>,
        _dt: f32,
    ) -> Vec<VisibleNode> {

        // INPUT
        for p in &perturbations {
            self.field.apply(p);
        }

        self.field.dissipate();

        let mut out = Vec::new();

        let mut total_energy: f32 = 0.0;
        let mut max_energy: f32 = 0.0;

        // finn max
        for cell in &self.field.cells {
            let v = cell.value;
            let strength =
                (v[0]*v[0] + v[1]*v[1] + v[2]*v[2]).sqrt();

            if strength > max_energy {
                max_energy = strength;
            }
        }

        let norm = max_energy.max(1.0);
        let size = self.size as f32;

        for (i, cell) in self.field.cells.iter().enumerate() {

            let v = cell.value;

            let strength =
                (v[0]*v[0] + v[1]*v[1] + v[2]*v[2]).sqrt();

            let s = strength / norm;

            total_energy += s;

            if s < 0.005 {
                continue;
            }

            let x = (i % self.size) as f32 / size - 0.5;
            let y = ((i / self.size) % self.size) as f32 / size - 0.5;

            // 🔥 viktig: gir dybde
            let z = v[2] * 500.0;

            let pos = [
                x * 2000.0,
                y * 2000.0,
                z,
            ];

            out.push(VisibleNode {
                pos,
                energy: s * 30.0,
                coherence: s,
                tension: v[2],
            });
        }

        let count = out.len();

        self.last_node_count = count;

        self.last_avg_energy = if count > 0 {
            total_energy / count as f32
        } else {
            0.0
        };

        self.last_max_energy = max_energy;

        out
    }
}