mod biome;
mod climate;
mod entity;
mod eternal_room;
mod math;
mod observatory;
mod relational_link;
mod types;
mod world;
mod world_snapshot;
mod yggdrasil_adapter;

use world::World;
use world_snapshot::WorldSnapshot;
use relational_link::YggdrasilLink;

use std::thread;
use std::time::Duration;

fn main() {

    println!("==============================================");
    println!(" YGGDRASIL RELATIONAL BIOSPHERE");
    println!("==============================================");

    let mut world = World::new();

    let link = YggdrasilLink::new();
    let dt = 0.1;

    let mut tick: u64 = 0;

    loop {

        // ------------------------------------------------
        // SIMULATION STEP
        // ------------------------------------------------

        world.room.tick(dt);

        // ------------------------------------------------
        // SNAPSHOT (REN OBSERVASJON)
        // ------------------------------------------------

        let snapshot =
            WorldSnapshot::generate_from_world(&world);

        println!(
            "WORLD | tick:{} | nodes:{}",
            tick,
            snapshot.nodes.len()
        );

        // ------------------------------------------------
        // NODE DEBUG (OK å beholde)
        // ------------------------------------------------

        for n in &snapshot.nodes {

            println!(
                "NODE | id:{} | pos:[{:.1},{:.1},{:.1}] | coh:{:.3} | energy:{:.3}",
                n.id,
                n.pos.x,
                n.pos.y,
                n.pos.z,
                n.coherence,
                n.energy
            );
        }

        // ------------------------------------------------
        // RFP3 EMISSION (ENESTE NETTVERK)
        // ------------------------------------------------

        link.broadcast(&snapshot, &world);

        tick += 1;

        thread::sleep(Duration::from_millis(50));
    }
}