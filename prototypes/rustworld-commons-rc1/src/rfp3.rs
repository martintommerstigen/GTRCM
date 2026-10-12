//! Strict decoder for the historical 48-byte RFP3 relational-core UDP payload.
//!
//! No authority or identity verification is present in the legacy format.
//! This module MUST NOT be used to admit peers, assign care, enter homes,
//! modify a 525 CORE, or infer consent from node_id/coherence/capability.

pub const SIZE: usize = 16 + 4 + 4 + 6 * 4;

#[derive(Debug, Clone, Copy, PartialEq)]
pub struct UntrustedTelemetry {
    pub claimed_node_id: u128,
    pub coherence: f32,
    pub markov_extent: f32,
    pub vector: [f32; 6],
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ParseError {
    BadLength,
    NonFinite,
}

impl UntrustedTelemetry {
    pub fn parse(bytes: &[u8]) -> Result<Self, ParseError> {
        if bytes.len() != SIZE {
            return Err(ParseError::BadLength);
        }
        let mut id = [0u8; 16];
        id.copy_from_slice(&bytes[..16]);
        let read = |offset: usize| -> f32 {
            f32::from_le_bytes(bytes[offset..offset + 4].try_into().expect("validated packet size"))
        };
        let coherence = read(16);
        let markov_extent = read(20);
        let mut vector = [0f32; 6];
        for (i, value) in vector.iter_mut().enumerate() {
            *value = read(24 + i * 4);
        }
        if !coherence.is_finite() || !markov_extent.is_finite() ||
            !vector.iter().all(|v| v.is_finite()) {
            return Err(ParseError::NonFinite);
        }
        Ok(Self {
            claimed_node_id: u128::from_le_bytes(id),
            coherence, markov_extent, vector,
        })
    }

    /// Fixture encoder only; it does not sign or authenticate the node.
    pub fn encode_for_lab(self) -> Result<[u8; SIZE], ParseError> {
        if !self.coherence.is_finite() || !self.markov_extent.is_finite() ||
            !self.vector.iter().all(|v| v.is_finite()) {
            return Err(ParseError::NonFinite);
        }
        let mut bytes = [0u8; SIZE];
        bytes[..16].copy_from_slice(&self.claimed_node_id.to_le_bytes());
        for (i, value) in [self.coherence, self.markov_extent]
            .into_iter().chain(self.vector).enumerate() {
            let start = 16 + i * 4;
            bytes[start..start + 4].copy_from_slice(&value.to_le_bytes());
        }
        Ok(bytes)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn fixture() -> UntrustedTelemetry {
        UntrustedTelemetry { claimed_node_id: (1u128 << 100) + 1234,
            coherence: 0.65, markov_extent: 0.31,
            vector: [0.2, 0.3, -0.1, 0.4, 0.5, 0.6] }
    }

    #[test]
    fn exact_layout_roundtrip() {
        let p = fixture();
        let b = p.encode_for_lab().unwrap();
        assert_eq!(b.len(), 48);
        assert_eq!(&b[..16], &p.claimed_node_id.to_le_bytes());
        assert_eq!(UntrustedTelemetry::parse(&b), Ok(p));
    }

    #[test]
    fn short_or_long_packets_fail() {
        for n in [0, 16, 47, 49, 512] {
            assert_eq!(UntrustedTelemetry::parse(&vec![0u8; n]), Err(ParseError::BadLength));
        }
    }

    #[test]
    fn nonfinite_values_fail() {
        let mut p = fixture().encode_for_lab().unwrap();
        p[16..20].copy_from_slice(&f32::NAN.to_le_bytes());
        assert_eq!(UntrustedTelemetry::parse(&p), Err(ParseError::NonFinite));
        assert_eq!(UntrustedTelemetry { coherence: f32::INFINITY, ..fixture() }
            .encode_for_lab(), Err(ParseError::NonFinite));
    }

    #[test]
    fn node_id_is_untrusted_and_mutable() {
        let mut p = fixture().encode_for_lab().unwrap();
        let original = UntrustedTelemetry::parse(&p).unwrap();
        p[..16].copy_from_slice(&11u128.to_le_bytes());
        let altered = UntrustedTelemetry::parse(&p).unwrap();
        assert_ne!(original.claimed_node_id, altered.claimed_node_id);
        assert_eq!(original.vector, altered.vector);
        // No conversion from UntrustedTelemetry into an authorized SessionId.
    }
}