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

#[derive(Copy, Clone, Debug)]
pub struct RelationalVector {
    pub values: [Scalar; REL_DIM],
}

impl RelationalVector {
    pub fn norm(&self) -> Scalar {
        self.values.iter().map(|v| v * v).sum::<Scalar>().sqrt()
    }
}

#[derive(Copy, Clone, Debug)]
pub struct CapabilityVector {
    pub values: [Scalar; REL_DIM],
}