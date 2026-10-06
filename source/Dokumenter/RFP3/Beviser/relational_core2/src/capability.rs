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
    let mut na = 0.0;
    let mut nb = 0.0;

    for i in 0..REL_DIM {
        dot += a.values[i] * b.values[i];
        na += a.values[i] * a.values[i];
        nb += b.values[i] * b.values[i];
    }

    if na == 0.0 || nb == 0.0 {
        return 0.0;
    }

    dot / (na.sqrt() * nb.sqrt())
}