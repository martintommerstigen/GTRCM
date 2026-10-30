use crate::node::Node;

pub fn couple(a: &Node, b: &Node) -> (f32, f32, f32, f32) {
    let base = 0.02;

    let a_coh = a.msg.header.coherence;
    let a_eng = a.msg.vector.values[1];

    let b_coh = b.msg.header.coherence;
    let b_eng = b.msg.vector.values[1];

    // Anchor → normal
    if a.is_anchor && !b.is_anchor {
        let s = base * a.anchor_strength;
        return (
            0.0,
            0.0,
            (a_coh - b_coh) * s,
            (a_eng - b_eng) * s,
        );
    }

    if b.is_anchor && !a.is_anchor {
        let s = base * b.anchor_strength;
        return (
            (b_coh - a_coh) * s,
            (b_eng - a_eng) * s,
            0.0,
            0.0,
        );
    }

    // Anchor ↔ Anchor
    if a.is_anchor && b.is_anchor {
        let diff = (a_coh - b_coh).abs();
        let affinity = 1.0 - diff;

        let s = base * affinity * 0.1;

        let dc = (b_coh - a_coh) * s;
        let de = (b_eng - a_eng) * s;

        return (dc, de, -dc, -de);
    }

    // Normal
    let dc = (b_coh - a_coh) * base;
    let de = (b_eng - a_eng) * base;

    (dc, de, -dc, -de)
}
