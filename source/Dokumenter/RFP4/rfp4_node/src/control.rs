use std::io::{self, Read};
use std::sync::{Arc, Mutex};
use std::thread;

#[derive(Debug)]
pub struct ControlState {
    pub frequency: f32,
    pub phase: f32,
    pub coherence_threshold: f32,
    pub enable_macro: bool,
}

impl ControlState {
    pub fn new() -> Self {
        Self {
            frequency: 13.37,
            phase: 0.0,
            coherence_threshold: 0.3,
            enable_macro: true,
        }
    }
}

pub fn spawn_control_thread(state: Arc<Mutex<ControlState>>) {

    thread::spawn(move || {

        println!("\n=== CONTROL PANEL ===");
        println!("q/a: freq +/-");
        println!("w/s: phase +/-");
        println!("e/d: coherence threshold +/-");
        println!("m: toggle macro");
        println!("=====================\n");

        let stdin = io::stdin();

        for byte in stdin.bytes() {
            let Ok(b) = byte else { continue };
            let mut state = state.lock().unwrap();

            match b as char {

                // frequency
                'q' => state.frequency += 0.1,
                'a' => state.frequency -= 0.1,

                // phase
                'w' => state.phase += 0.1,
                's' => state.phase -= 0.1,

                // coherence threshold
                'e' => state.coherence_threshold += 0.05,
                'd' => state.coherence_threshold -= 0.05,

                // toggle macro
                'm' => state.enable_macro = !state.enable_macro,

                _ => {}
            }

            println!(
                "\nCTRL | f:{:.2} phase:{:.2} thr:{:.2} macro:{}",
                state.frequency,
                state.phase,
                state.coherence_threshold,
                state.enable_macro
            );
        }
    });
}