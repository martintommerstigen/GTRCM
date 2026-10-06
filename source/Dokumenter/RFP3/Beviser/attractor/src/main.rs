mod emitter;

use emitter::Attractor;
use std::{thread, time::Duration};

fn main() {

    println!("Attractor Lab");

    let attractor = Attractor::new();

    loop {

        attractor.emit_attractor();

        thread::sleep(Duration::from_millis(30));
    }
}