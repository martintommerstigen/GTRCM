use serde::{Serialize, Deserialize};

#[derive(Serialize, Deserialize, Debug, Copy, Clone)]
#[repr(C)] // Sikrer at Swift på iPhone kan lese bytene direkte
pub struct WorldPacketV0 {
    pub version: u8,
    pub room_type: u8,   // 0=Womb, 1=Kindergarten, 2=School, 3=University
    pub pressure: f32,   // ∇C (Felttrykk/Ubehag)
    pub red: f32,
    pub green: f32,
    pub blue: f32,
    pub hz: f32,         // Den akustiske bæreren
    pub inertia: f32,    // 0.01-konstanten (Treghet)
}

impl WorldPacketV0 {
    pub fn new() -> Self {
        Self {
            version: 1,
            room_type: 1, // Starter i Barnehage
            pressure: 0.0,
            red: 0.1,
            green: 0.1,
            blue: 0.1,
            hz: 110.0,
            inertia: 0.01,
        }
    }
}