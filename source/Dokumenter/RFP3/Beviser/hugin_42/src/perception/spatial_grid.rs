use std::collections::HashMap;

pub struct SpatialGrid {
    pub cell_size: f32,
    pub cells: HashMap<(i32, i32, i32), Vec<usize>>,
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

    pub fn insert(&mut self, pos: [f32; 3], idx: usize) {
        let cell = (
            (pos[0] / self.cell_size).floor() as i32,
            (pos[1] / self.cell_size).floor() as i32,
            (pos[2] / self.cell_size).floor() as i32,
        );

        self.cells.entry(cell).or_insert_with(Vec::new).push(idx);
    }
}