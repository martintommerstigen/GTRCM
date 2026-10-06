use crate::types::Scalar;

#[derive(Copy, Clone, Debug)]
pub struct Perturbation {
    pub position: [Scalar; 3],
    pub direction: [Scalar; 3],
    pub amplitude: Scalar,
    pub coherence: Scalar,
    pub entropy: Scalar, // 🔥 ny
}

impl Perturbation {
    pub fn to_bytes(&self) -> [u8; 36] {
        let mut buf = [0u8; 36];
        let mut o = 0;

        for v in self.position {
            buf[o..o+4].copy_from_slice(&v.to_le_bytes());
            o += 4;
        }

        for v in self.direction {
            buf[o..o+4].copy_from_slice(&v.to_le_bytes());
            o += 4;
        }

        buf[o..o+4].copy_from_slice(&self.amplitude.to_le_bytes());
        o += 4;

        buf[o..o+4].copy_from_slice(&self.coherence.to_le_bytes());
        o += 4;

        buf[o..o+4].copy_from_slice(&self.entropy.to_le_bytes());

        buf
    }

    pub fn from_bytes(data: &[u8]) -> Option<Self> {
        if data.len() < 36 {
            return None;
        }

        let mut o = 0;

        let mut read = |d: &[u8], o: &mut usize| {
            let mut b = [0u8; 4];
            b.copy_from_slice(&d[*o..*o+4]);
            *o += 4;
            f32::from_le_bytes(b)
        };

        let mut pos = [0.0; 3];
        let mut dir = [0.0; 3];

        for i in 0..3 { pos[i] = read(data, &mut o); }
        for i in 0..3 { dir[i] = read(data, &mut o); }

        let amplitude = read(data, &mut o);
        let coherence = read(data, &mut o);
        let entropy = read(data, &mut o);

        Some(Self {
            position: pos,
            direction: dir,
            amplitude,
            coherence,
            entropy,
        })
    }
}