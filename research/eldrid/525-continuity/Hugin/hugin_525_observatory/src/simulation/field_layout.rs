pub struct FieldLayout;

impl FieldLayout {
    pub fn embed(_id: u128, v: &[f32; 6]) -> [f32; 3] {
        let x = v[0] - 0.5;
        let y = v[1] - 0.5;
        let z = v[2] - 0.5;

        [
            x * 800.0,
            y * 800.0,
            z * 800.0
        ]
    }
}