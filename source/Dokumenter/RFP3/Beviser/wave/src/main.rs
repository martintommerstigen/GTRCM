mod emitter;

use emitter::WaveEmitter;
use std::{thread, time::Duration};

fn main() {

    println!("Wave Lab");

    let emitter = WaveEmitter::new();

    let mut t: f32 = 0.0;

    loop {

        emitter.emit_wave(t);

        t += 1.0;

        thread::sleep(Duration::from_millis(30));
    }
}