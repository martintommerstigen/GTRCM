mod emitter;

use emitter::Emitter;
use std::{thread, time::Duration};

fn main() {

    println!("Mass Emergence Lab");

    let emitter = Emitter::new();

    let mut t = 0;

    loop {

        // --------------------------------
        // TO KLUMPER (forskjellig “masse”)
        // --------------------------------

        emitter.emit_mass([0.3, 0.5, 0.0], 0.1); // liten
        emitter.emit_mass([0.7, 0.5, 0.0], 0.8); // stor

        // --------------------------------
        // EKSTERN KRAFT (fra venstre)
        // --------------------------------

        if t % 50 == 0 {
            emitter.emit_force(
                [0.0, 0.5, 0.0],
                [1.0, 0.0, 0.0],
                0.8,
            );
        }

        t += 1;

        thread::sleep(Duration::from_millis(30));
    }
}