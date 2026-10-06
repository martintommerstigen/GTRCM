use std::convert::TryInto;

#[repr(C)]
#[derive(Clone, Copy, Debug)]
pub struct RfpPacketV4 {
    pub node_id: u128,
    pub frequency: f32,
    pub phase: f32,
    pub amplitude: f32,
    pub coherence: f32,
    pub vector: [f32; 6],
}

impl RfpPacketV4 {

    pub fn to_bytes(&self) -> [u8; 64] {

        let mut buf = [0u8; 64];
        let mut o = 0;

        buf[o..o+16].copy_from_slice(&self.node_id.to_le_bytes());
        o += 16;

        for f in [
            self.frequency,
            self.phase,
            self.amplitude,
            self.coherence,
        ] {
            buf[o..o+4].copy_from_slice(&f.to_le_bytes());
            o += 4;
        }

        for v in &self.vector {
            buf[o..o+4].copy_from_slice(&v.to_le_bytes());
            o += 4;
        }

        buf
    }

    pub fn from_bytes(data: &[u8]) -> Option<Self> {

        if data.len() < 64 { return None; }

        let node_id = u128::from_le_bytes(data[0..16].try_into().ok()?);

        let mut o = 16;

        let mut read_f32 = || {
            let v = f32::from_le_bytes(data[o..o+4].try_into().ok()?);
            o += 4;
            Some(v)
        };

        Some(Self {
            node_id,
            frequency: read_f32()?,
            phase: read_f32()?,
            amplitude: read_f32()?,
            coherence: read_f32()?,
            vector: [
                read_f32()?, read_f32()?, read_f32()?,
                read_f32()?, read_f32()?, read_f32()?,
            ],
        })
    }
}