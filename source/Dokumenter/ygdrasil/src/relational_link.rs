use relational_core::network::{RelationalLink, RelationalMessage};

use crate::world_snapshot::WorldSnapshot;
use crate::world::World;

pub struct YggdrasilLink {
    link: RelationalLink,
}

impl YggdrasilLink {
    pub fn new() -> Self {
        Self {
            link: RelationalLink::new(),
        }
    }

    pub fn broadcast(&self, snapshot: &WorldSnapshot, world: &World) {
        let messages: Vec<RelationalMessage> =
            snapshot.to_network_messages(world);

        self.link.broadcast_nodes(&messages);
    }
}