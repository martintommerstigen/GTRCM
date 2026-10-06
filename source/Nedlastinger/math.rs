pub fn clamp(v: f64, min: f64, max: f64) -> f64 {
    if v < min { min } else if v > max { max } else { v }
}

pub fn resonance(a: f64, b: f64, tolerance: f64) -> f64 {
    // Smalere tolerance => mer brutal fase
    let diff = (a - b).abs();
    clamp(1.0 - diff / tolerance, 0.0, 1.0)
}