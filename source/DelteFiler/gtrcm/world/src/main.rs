mod protocol;
use protocol::WorldPacketV0;
use std::net::UdpSocket; 
use std::thread;
use std::time::Duration;

// MARK: - Field Constants
const GLOBAL_STIFFNESS: f32 = 0.5;
const CLIMATE_INERTIA: f32 = 0.01;
const SLOW_TICK_RATE: u64 = 5;

// MARK: - GRUNNMUREN (Denne mangler i bildene dine!)
struct FieldState {
    packet: WorldPacketV0,
    socket: UdpSocket,
    temporal_density: f32,
}

impl FieldState {
    fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:0").expect("Kunne ikke binde socket");
        socket.set_broadcast(true).expect("Kunne ikke aktivere broadcast");
        
        Self {
            packet: WorldPacketV0::new(),
            socket,
            temporal_density: 1.0,
        }
    }

    fn update(&mut self, aggregate_entropy: f32, average_resonance: [f32; 3]) {
        self.packet.pressure = (aggregate_entropy * GLOBAL_STIFFNESS) - 0.2;
        self.packet.red += (average_resonance[0] - self.packet.red) * CLIMATE_INERTIA;
        self.packet.green += (average_resonance[1] - self.packet.green) * CLIMATE_INERTIA;
        self.packet.blue += (average_resonance[2] - self.packet.blue) * CLIMATE_INERTIA;
        
        let modulation = self.packet.pressure * 0.05;
        self.packet.hz = 110.0 * (1.0 + modulation);
        self.temporal_density = 1.0 + (self.packet.pressure * 0.1);

        self.broadcast();
        self.report();
    }

    fn broadcast(&self) {
        let encoded: Vec<u8> = bincode::serialize(&self.packet).unwrap_or_default();
        let _ = self.socket.send_to(&encoded, "255.255.255.255:5250");
    }

    fn report(&self) {
        println!(
            "🟢 RTX Tick | Pressure: {:.3} | Hz: {:.2} | Rhythm: {:.2} | RGB: [{:.2}, {:.2}, {:.2}]",
            self.packet.pressure, self.packet.hz, self.temporal_density,
            self.packet.red, self.packet.green, self.packet.blue
        );
    }
}

fn main() {
    let mut state = FieldState::new();
    println!("🟢 RTX Field Generator Online. Modus: Barnehage.");

    loop {
        let simulated_entropy = 0.4;
        let simulated_resonance = [0.2, 0.1, 0.8];
        state.update(simulated_entropy, simulated_resonance);
        thread::sleep(Duration::from_secs(SLOW_TICK_RATE));
    }
}