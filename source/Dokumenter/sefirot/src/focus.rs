use crate::field::Field;

#[derive(Debug, Clone)]
pub struct FocusChannel {
    pub target_field: usize,
    pub intensity: f64,
}

impl FocusChannel {
    pub fn new(target_field: usize, intensity: f64) -> Self {
        Self { target_field, intensity }
    }

    pub fn inject(&self, fields: &mut [Field]) {
        if let Some(f) = fields.get_mut(self.target_field) {
            // Tvinger feltet mot en intensjon, men respekterer grensene
            f.activation = (f.activation + self.intensity).clamp(0.0, 1.0);
        }
    }
}