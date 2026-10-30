use crate::node::Node;
use relational_core::network::RelationalMessage;
use relational_core::types::REL_DIM;

/// A bounded external observation, never an owned local Core state.
#[derive(Clone, Debug)]
pub struct RemoteShadow {
    pub id: u128,
    pub coherence: f32,
    pub energy: f32,
    pub values: [f32; REL_DIM],
    pub last_seen_step: u64,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Admission {
    NewShadow,
    UpdatedShadow,
    RejectedLocalIdentity,
    RejectedInvalid,
    RejectedCapacity,
}

pub const MAX_REMOTE_SHADOWS: usize = 256;
pub const SHADOW_TTL_STEPS: u64 = 200;

/// No sender authentication yet. An unknown source can still
/// forge an external identifier. That observation is not an identity.
pub fn admit(
    locals: &[Node],
    shadows: &mut Vec<RemoteShadow>,
    message: RelationalMessage,
    tick: u64,
) -> Admission {
    let id = message.header.node_id;
    let coh = message.header.coherence;
    let extent = message.header.markov_extent;
    let vals = message.vector.values;

    // The historic local ID space is u64. Reject truncation aliases.
    if id == 0 || id > u64::MAX as u128 || !coh.is_finite()
        || !(0.0..=1.0).contains(&coh)
        || !extent.is_finite() || !(0.0..=1.0).contains(&extent)
        || vals.iter().any(|v| !v.is_finite() || v.abs() > 1.0)
        || !(0.0..=1.0).contains(&vals[1])
    {
        return Admission::RejectedInvalid;
    }

    if locals.iter().any(|node| node.id as u128 == id) {
        return Admission::RejectedLocalIdentity;
    }

    if let Some(existing) = shadows.iter_mut().find(|s| s.id == id) {
        existing.coherence = coh;
        existing.energy = vals[1];
        existing.values = vals;
        existing.last_seen_step = tick;
        return Admission::UpdatedShadow;
    }

    if shadows.len() >= MAX_REMOTE_SHADOWS {
        return Admission::RejectedCapacity;
    }
    shadows.push(RemoteShadow {
        id, coherence: coh, energy: vals[1], values: vals,
        last_seen_step: tick,
    });
    Admission::NewShadow
}

pub fn expire(shadows: &mut Vec<RemoteShadow>, tick: u64) {
    shadows.retain(|s| tick.saturating_sub(s.last_seen_step) < SHADOW_TTL_STEPS);
}

#[cfg(test)]
mod tests {
    use super::*;
    use relational_core::types::RelationalVector;

    fn inbound(id: u128, coherence: f32, energy: f32) -> RelationalMessage {
        let mut vector = RelationalVector { values: [0.0; REL_DIM] };
        vector.values[1] = energy;
        let mut message = RelationalMessage::new(id, vector);
        message.header.coherence = coherence;
        message
    }

    #[test]
    fn forged_anchor_id_cannot_overwrite_local_node() {
        let locals = vec![Node::anchor(1, 0.9, 0.2, 0.15)];
        let before = locals[0].msg.to_bytes();
        let mut shadows = Vec::new();
        let outcome = admit(&locals, &mut shadows, inbound(1, 0.01, 1.0), 1);
        assert_eq!(outcome, Admission::RejectedLocalIdentity);
        assert!(shadows.is_empty());
        assert_eq!(locals[0].msg.to_bytes(), before);
    }

    #[test]
    fn remote_id_changes_only_its_shadow() {
        let locals = vec![Node::anchor(1, 0.9, 0.2, 0.15)];
        let original = locals[0].msg.to_bytes();
        let mut shadows = Vec::new();
        assert_eq!(admit(&locals, &mut shadows, inbound(51, 0.8, 0.4), 1),
                   Admission::NewShadow);
        assert_eq!(admit(&locals, &mut shadows, inbound(51, 0.5, 0.7), 2),
                   Admission::UpdatedShadow);
        assert_eq!(shadows.len(), 1);
        assert_eq!(shadows[0].energy, 0.7);
        assert_eq!(shadows[0].coherence, 0.5);
        assert_eq!(locals[0].msg.to_bytes(), original);
    }

    #[test]
    fn reject_nonfinite_out_of_range_and_colliding_id() {
        let locals = vec![];
        let mut shadows = Vec::new();
        assert_eq!(admit(&locals, &mut shadows, inbound(7, f32::NAN, 0.5), 1),
                   Admission::RejectedInvalid);
        assert_eq!(admit(&locals, &mut shadows, inbound(7, 0.5, f32::INFINITY), 1),
                   Admission::RejectedInvalid);
        assert_eq!(admit(&locals, &mut shadows, inbound(7, 0.5, 4.0), 1),
                   Admission::RejectedInvalid);
        assert_eq!(admit(&locals, &mut shadows, inbound((1u128 << 64)+1, 0.5, 0.5), 1),
                   Admission::RejectedInvalid);
        assert!(shadows.is_empty());
    }

    #[test]
    fn bound_untrusted_input_by_capacity_and_expiry() {
        let locals = Vec::new();
        let mut shadows = Vec::new();
        for id in 100..100+(MAX_REMOTE_SHADOWS as u128) {
            assert_eq!(admit(&locals, &mut shadows, inbound(id, 0.4, 0.5), 1),
                       Admission::NewShadow);
        }
        assert_eq!(admit(&locals, &mut shadows, inbound(50000, 0.4, 0.5), 1),
                   Admission::RejectedCapacity);
        expire(&mut shadows, SHADOW_TTL_STEPS+1);
        assert!(shadows.is_empty());
        assert_eq!(admit(&locals, &mut shadows, inbound(50000, 0.4, 0.5),
                         SHADOW_TTL_STEPS+1), Admission::NewShadow);
    }
}
