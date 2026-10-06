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
        // SNAPSHOT
        // ------------------------------------------------

        let snapshot =
            WorldSnapshot::generate_from_world(&world);

        println!(
            "WORLD | tick:{} | nodes:{}",
            tick,
            snapshot.nodes.len()
        );

        // ------------------------------------------------
        // NODE DEBUG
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
        // NETWORK DEBUG
        // ------------------------------------------------

        let messages =
            snapshot.to_network_messages(&world);

        println!("--- NETWORK EXPORT ---");

        for msg in &messages {

            let v = msg.vector.values;

            println!(
                "MSG | id:{} | coh:{:.3} | extent:{:.3} | vec:[{:.3},{:.3},{:.3},{:.3},{:.3},{:.3}]",
                msg.header.node_id,
                msg.header.coherence,
                msg.header.markov_extent,
                v[0], v[1], v[2], v[3], v[4], v[5]
            );
        }

        // ------------------------------------------------
        // SEND TO HUGIN
        // ------------------------------------------------

        link.broadcast(&snapshot, &world);
        tick += 1;

        thread::sleep(Duration::from_millis(50));
    }
}
