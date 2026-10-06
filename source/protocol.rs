use serde::{Serialize, Deserialize};

#[derive(Serialize, Deserialize, Debug, Copy, Clone)]
#[repr(C)] // Sikrer minne-layout som er kompatibel med C og Swift
pub struct WorldPacketV0 {
    pub version: u8,         // 0x01
    pub room_type: u8,       // 0=Womb, 1=Kindergarten, osv.
    pub pressure: f32,       // ∇C (Felttrykk)
    pub red: f32,            // Visuell bølge
    pub green: f32,          // Visuell bølge
    pub blue: f32,           // Visuell bølge
    pub hz: f32,             // Akustisk bærer
    pub inertia: f32,        // Feltets nåværende treghet
}

impl WorldPacketV0 {
    pub fn to_bytes(&self) -> Vec<u8> {
        bincode::serialize(self).unwrap_or_default()
    }
}