use crate::types::{Scalar, Coherence};

pub fn coupling_strength(
    compatibility: Scalar,
    sender_coherence: Coherence,
    receiver_plasticity: Scalar,
) -> Scalar {

    let base = compatibility * compatibility;
    let modulation = sender_coherence * receiver_plasticity;

    let k = base * modulation;

    k / (0.1 + k)
}