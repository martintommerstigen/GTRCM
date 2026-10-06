#[derive(Clone, Debug)]
pub struct NodeState {
    pub id: u128,
    pub pos: [f32; 3],
    pub coherence: f32,
    pub energy: f32,
    pub vector: [f32; 6],
}

#[derive(Clone)]
pub struct CoreSnapshot {
    pub global_coherence: f32,
    pub nodes: Vec<NodeState>,
}

// ----------------------------
// RFP4 (40 bytes)
// ----------------------------

#[repr(C)]
#[derive(Clone, Copy)]
pub struct RfpPacketV4 {
    pub frequency: f32,
    pub phase: f32,
    pub amplitude: f32,
    pub coherence: f32,
    pub vector: [f32; 6],
}

impl RfpPacketV4 {

    pub fn to_bytes(&self) -> [u8; 40] {
        let mut buf = [0u8; 40];
        let mut o = 0;

        let mut write = |v: f32| {
            buf[o..o+4].copy_from_slice(&v.to_le_bytes());
            o += 4;
        };

        write(self.frequency);
        write(self.phase);
        write(self.amplitude);
        write(self.coherence);

        for v in &self.vector {
            write(*v);
        }

        buf
    }

    pub fn from_bytes(data: &[u8]) -> Option<Self> {
        if data.len() < 40 { return None; }

        let read = |o: usize| {
            f32::from_le_bytes(data[o..o+4].try_into().unwrap())
        };

        Some(Self {
            frequency: read(0),
            phase: read(4),
            amplitude: read(8),
            coherence: read(12),
            vector: [
                read(16), read(20), read(24),
                read(28), read(32), read(36)
            ],
        })
    }
}