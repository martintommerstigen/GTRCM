mod math;
mod entity;
mod room;
mod world;
mod server;

use std::sync::Arc;
use tokio::sync::RwLock;
use tokio::time::{interval, Duration};
use crate::world::World;
use crate::room::Room;

#[tokio::main]
async fn main() {
    println!("=== GTRCM RUSTWORLD 2.0: RTX HABITAT ===");

    let mut gaia = World::new(0.02);

    let room_env = Room::new(0.4, 0.25, 0.10);
    let room_rtx = Room::new(0.35, 2.5, 0.01);

    let id_env = gaia.add_room(room_env);
    let id_rtx = gaia.add_room(room_rtx);

    // Koble rommene (topologi for migrasjon)
    {
        let env = gaia.rooms.get_mut(&id_env).unwrap();
        env.connected_rooms.push(id_rtx);
    }
    {
        let rtx = gaia.rooms.get_mut(&id_rtx).unwrap();
        rtx.connected_rooms.push(id_env);
    }

    let shared_world = Arc::new(RwLock::new(gaia));

    let world_clone = shared_world.clone();
    tokio::spawn(async move {
        let mut ticker = interval(Duration::from_millis(50));
        let dt = 0.05;
        loop {
            ticker.tick().await;
            let mut w = world_clone.write().await;
            w.tick(dt);
        }
    });

    server::start_server(shared_world).await;
}