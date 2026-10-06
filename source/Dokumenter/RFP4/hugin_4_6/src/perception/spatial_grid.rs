use std::collections::HashMap;

pub struct SpatialGrid {
    cell_size: f32,
    cells: HashMap<(i32, i32, i32), Vec<usize>>,
}

impl SpatialGrid {

    pub fn new(size: f32) -> Self {
        Self {
            cell_size: size,
            cells: HashMap::new(),
        }
    }

    pub fn clear(&mut self) {
        self.cells.clear();
    }

    fn cell(&self, pos: [f32; 3]) -> (i32, i32, i32) {
        (
            (pos[0] / self.cell_size) as i32,
            (pos[1] / self.cell_size) as i32,
            (pos[2] / self.cell_size) as i32,
        )
    }

    pub fn insert(&mut self, pos: [f32; 3], idx: usize) {
        let c = self.cell(pos);
        self.cells.entry(c).or_default().push(idx);
    }

    pub fn neighbors(&self, pos: [f32; 3]) -> Vec<usize> {

        let base = self.cell(pos);
        let mut out = Vec::new();

        for dx in -1..=1 {
            for dy in -1..=1 {
                for dz in -1..=1 {

                    let key = (base.0 + dx, base.1 + dy, base.2 + dz);

                    if let Some(v) = self.cells.get(&key) {
                        out.extend(v);
                    }
                }
            }
        }

        out
    }
}