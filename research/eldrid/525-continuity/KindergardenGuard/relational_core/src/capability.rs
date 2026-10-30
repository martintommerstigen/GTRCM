use crate::types::{CapabilityVector, Scalar, REL_DIM};

pub fn compatibility_mask(a: &CapabilityVector, b: &CapabilityVector) -> CapabilityVector {
    let mut result = CapabilityVector { values: [0.0; REL_DIM] };
    for i in 0..REL_DIM {
        result.values[i] = a.values[i].min(b.values[i]);
    }
    result
}

pub fn compatibility_score(a: &CapabilityVector, b: &CapabilityVector) -> Scalar {
    let mut dot = 0.0;
    let mut norm_a = 0.0;
    let mut norm_b = 0.0;
    for i in 0..REL_DIM {
        dot += a.values[i] * b.values[i];
        norm_a += a.values[i] * a.values[i];
        norm_b += b.values[i] * b.values[i];
    }
    if norm_a == 0.0 || norm_b == 0.0 {
        return 0.0;
    }
    dot / (norm_a.sqrt() * norm_b.sqrt())
}
