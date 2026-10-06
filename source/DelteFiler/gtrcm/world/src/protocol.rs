use std::net::UdpSocket;
use std::time::{Duration, Instant};
use serde::{Serialize, Deserialize};

#[derive(Serialize, Deserialize, Debug)]
struct WorldPacketV0 {
    version: u8,
    room_type: u8,    // 0 = Livmor
    pressure: f32,    // Miljømessig spenning
    red: f32,         // 0.9
    green: f32,       // 0.1
    blue: f32,        // 0.1
    hz: f32,          // 110.0
    inertia: f32,     // 0.999
}

fn main() -> std::io::Result<()> {
    let socket = UdpSocket::bind("0.0.0.0:0")?;
    socket.set_broadcast(true)?;
    
    let mut climate = WorldPacketV0 {
        version: 0,
        room_type: 0,
        pressure: 0.05,
        red: 0.9,
        green: 0.1,
        blue: 0.1,
        hz: 110.0,
        inertia: 0.999,
    };

    println!("❤️ Room 0 Online. Klima: Stabil Livmor.");

    loop {
        // Kringkast feltet hvert 100ms (Diskret slow-tick)
        let encoded = bincode::serialize(&climate).unwrap();
        socket.send_to(&encoded, "255.255.255.255:5250")?;
        
        // Simuler minimal solar-drift i Hz
        climate.hz = 110.0 + (f32::sin(Instant::now().elapsed().as_secs_f32() * 0.1) * 0.5);
        
        std::thread::sleep(Duration::from_millis(100));
    }
}