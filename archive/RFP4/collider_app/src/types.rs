#[derive(Clone)]
pub struct Node {
    pub id: u32,
    pub pos: [f32; 2],
    pub vel: [f32; 2],
    pub coherence: f32,
    pub energy: f32,
}