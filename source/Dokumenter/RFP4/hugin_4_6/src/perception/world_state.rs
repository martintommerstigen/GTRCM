use super::engine::VisibleNode;
use super::spatial_grid::SpatialGrid;

pub struct WorldState {
    pub nodes: Vec<VisibleNode>,
    pub grid: SpatialGrid,
}

impl WorldState {

    pub fn new() -> Self {
        Self {
            nodes: Vec::new(),
            grid: SpatialGrid::new(50.0),
        }
    }

    pub fn update(&mut self, incoming: Vec<VisibleNode>) {

        self.nodes = incoming;

        self.grid.clear();

        for (i, n) in self.nodes.iter().enumerate() {
            self.grid.insert(n.pos, i);
        }
    }
}