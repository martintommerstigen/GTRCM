//world.rs

use crate::eternal_room::EternalRoom;
use crate::types::WorldSnapshot;

pub struct World {
    pub room: EternalRoom,
    pub tick: u64,
}

impl World {
    pub fn new() -> Self {
        Self {
            room: EternalRoom::new(),
            tick: 0,
        }
    }

    pub fn step(&mut self, dt: f64) {
        self.room.tick(dt);
        self.tick += 1;
    }

    pub fn snapshot(&self) -> WorldSnapshot {
        self.room.observe(self.tick)
    }
}