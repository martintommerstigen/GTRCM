use super::engine::PerceivedNode;

pub struct WorldState {
    pub nodes: Vec<PerceivedNode>,
}

impl WorldState {
    pub fn new() -> Self {
        Self { nodes: Vec::new() }
    }

    pub fn update(&mut self, nodes: Vec<PerceivedNode>) {
        self.nodes = nodes;
    }
}