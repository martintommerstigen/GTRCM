pub const REL_DIM: usize = 6;

#[repr(usize)]
#[derive(Copy, Clone, Debug)]
pub enum RelDim {
    GlobalCoherence = 0,
    DynamicActivity = 1,
    StructuralTension = 2,
    EntropicVariability = 3,
    TopologicalComplexity = 4,
    AdaptivePlasticity = 5,
}

pub type Scalar = f32;
pub type Coherence = Scalar;
pub type Entropy = Scalar;
pub type MarkovExtent = Scalar;

#[derive(Copy, Clone, Debug)]
pub struct RelationalVector {
    pub values: [Scalar; REL_DIM],
}

impl RelationalVector {
    // Deterministisk pseudo-noise for å garantere at universet er likt hver gang.
    pub fn pseudo_zero(seed: u128) -> Self {
        let mut v = [0.0; REL_DIM];
        for i in 0..REL_DIM {
            let s = seed.wrapping_add(i as u128);
            let x = (s ^ (s >> 33)).wrapping_mul(0xff51afd7ed558ccd);
            let noise = ((x & 0xffff) as f32) / 65535.0;
            
            let background = 0.0001;
            let fluctuation = (noise * 2.0 - 1.0) * 1e-4;
            v[i] = background + fluctuation;
        }
        Self { values: v }
    }

    pub fn norm(&self) -> Scalar {
        self.values.iter().map(|v| v * v).sum::<Scalar>().sqrt()
    }

    pub fn estimate_extent(&self) -> MarkovExtent {
        let coherence = self.values[RelDim::GlobalCoherence as usize];
        let complexity = self.values[RelDim::TopologicalComplexity as usize];
        let entropy = self.values[RelDim::EntropicVariability as usize];

        let stability = coherence * complexity;
        let noise = entropy + 0.01; 

        // Fast range som bevarer dynamikk uten å konvergere for fort
        (stability / (noise + stability)).clamp(0.0, 1.0)
    }
}

#[derive(Copy, Clone, Debug)]
pub struct CapabilityVector {
    pub values: [Scalar; REL_DIM],
}
