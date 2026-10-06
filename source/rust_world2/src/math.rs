pub fn clamp(value: f64, min: f64, max: f64) -> f64 {
    if value < min { min } else if value > max { max } else { value }
}

pub fn smooth_step(x: f64, edge0: f64, edge1: f64) -> f64 {
    let t = clamp((x - edge0) / (edge1 - edge0), 0.0, 1.0);
    t * t * (3.0 - 2.0 * t)
}

pub fn resonance(coherence_a: f64, coherence_b: f64) -> f64 {
    1.0 - (coherence_a - coherence_b).abs()
}