mod emitter;

use emitter::Disruptor;
use std::{thread, time::Duration};

fn main() {

    println!("Disruptor Lab");

    let disruptor = Disruptor::new();

    let mut t: f32 = 0.0;

    loop {

        disruptor.emit_disruption(t);

        t += 1.0;

        thread::sleep(Duration::from_millis(30));
    }
}