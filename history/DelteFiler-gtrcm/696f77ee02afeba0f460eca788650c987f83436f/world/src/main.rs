mod protocol;
use protocol::WorldPacketV0;
use std::thread;
use std::time::Duration;

// MARK: - Field Constants
const GLOBAL_STIFFNESS: f32 = 0.5;
const CLIMATE_INERTIA: f32 = 0.01;
const SLOW_TICK_RATE: u64 = 5;

struct FieldState {
    packet: WorldPacketV0,
}

impl FieldState {
    fn new() -> Self {
        Self {
            packet: WorldPacketV0::new(),
        }
    }

    fn update(&mut self, aggregate_entropy: f32, average_resonance: [f32; 3]) {
        // 1. Beregn trykk (∇C)
        self.packet.pressure = (aggregate_entropy * GLOBAL_STIFFNESS) - 0.2;

        // 2. Oppdater kromatisk felt med treghet
        self.packet.red += (average_resonance[0] - self.packet.red) * CLIMATE_INERTIA;
        self.packet.green += (average_resonance[1] - self.packet.green) * CLIMATE_INERTIA;
        self.packet.blue += (average_resonance[2] - self.packet.blue) * CLIMATE_INERTIA;

        // 3. Oppdater akustisk bærer (Hz) basert på trykk
        // Verden strammes akustisk ved økt trykk.
        let modulation = self.packet.pressure * 0.05;
        self.packet.hz = 110.0 * (1.0 + modulation);

        self.report();
    }

    fn report(&self) {
        println!(
            "🟢 RTX Tick | Room: {} | Pressure: {:.3} | Hz: {:.2} | RGB: [{:.2}, {:.2}, {:.2}]",
            self.packet.room_type,
            self.packet.pressure,
            self.packet.hz,
            self.packet.red,
            self.packet.green,
            self.packet.blue
        );
    }
}

fn main() {
    let mut state = FieldState::new();

    println!("🟢 RTX Field Generator Online.");
    println!("Modus: Barnehage. Status: Koherent.");

    loop {
        // Simulerte inndata fra feltet (før vi kobler til UDP-server)
        let simulated_entropy = 0.4;
        let simulated_resonance = [0.2, 0.1, 0.8];

        state.update(simulated_entropy, simulated_resonance);

        // Ontologisk treghet
        thread::sleep(Duration::from_secs(SLOW_TICK_RATE));
    }
}