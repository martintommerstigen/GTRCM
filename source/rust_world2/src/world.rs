use std::collections::HashMap;
use uuid::Uuid;
use crate::room::Room;
use crate::entity::Entity;
use crate::math::resonance;

pub struct World {
    pub rooms: HashMap<Uuid, Room>,
    pub migration_cost: f64,
}

impl World {
    pub fn new(migration_cost: f64) -> Self {
        Self {
            rooms: HashMap::new(),
            migration_cost,
        }
    }

    pub fn add_room(&mut self, room: Room) -> Uuid {
        let id = room.id;
        self.rooms.insert(id, room);
        id
    }

    pub fn tick(&mut self, dt: f64) {
        // Terraforming
        for room in self.rooms.values_mut() {
            room.update_field_memory(dt);
        }

        let room_states: HashMap<Uuid, f64> = self.rooms.iter()
            .map(|(id, r)| (*id, r.ambient_coherence))
            .collect();

        let mut migrations: Vec<(Uuid, Entity)> = Vec::new();

        for room in self.rooms.values_mut() {
            let mut i = 0;
            while i < room.entities.len() {
                let entity = &mut room.entities[i];

                if !entity.active {
                    i += 1;
                    continue;
                }

                entity.tick_local(
                    room.ambient_coherence,
                    room.ambient_entropy,
                    room.resource_flux,
                    dt
                );

                let current_res = resonance(entity.coherence, room.ambient_coherence);
                let mut best_room = room.id;
                let mut best_res = current_res;

                for neighbor_id in &room.connected_rooms {
                    if let Some(&neighbor_coherence) = room_states.get(neighbor_id) {
                        let r = resonance(entity.coherence, neighbor_coherence);
                        if r > best_res + self.migration_cost {
                            best_room = *neighbor_id;
                            best_res = r;
                        }
                    }
                }

                if best_room != room.id {
                    let mut moving = room.entities.remove(i);
                    moving.active = true;
                    migrations.push((best_room, moving));
                } else {
                    i += 1;
                }
            }
        }

        for (dest_id, entity) in migrations {
            if let Some(dest_room) = self.rooms.get_mut(&dest_id) {
                dest_room.entities.push(entity);
            }
        }
    }
}