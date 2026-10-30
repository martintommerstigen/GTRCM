mod inbound_guard;
mod coupling;
mod node;
mod world;

use node::Node;
use world::World;

use std::{thread, time::Duration};

fn main() {
    let mut world = World::new();

    // Anchors
    world.add_node(Node::anchor(1, 0.9, 0.2, 0.15)); // RO
    world.add_node(Node::anchor(2, 0.8, 0.9, 0.15)); // LEK
    world.add_node(Node::anchor(3, 0.2, 0.8, 0.15)); // KAOS
    world.add_node(Node::anchor(4, 0.3, 0.2, 0.15)); // TÅKE

    loop {
        world.step();

        for n in &world.nodes {
            println!(
                "id={} coh={:.2} eng={:.2} anchor={}",
                n.id,
                n.msg.header.coherence,
                n.msg.vector.values[1],
                n.is_anchor
            );
        }

        println!("---");

        thread::sleep(Duration::from_millis(50));

        println!("nodes: {}", world.nodes.len());
    }
}
