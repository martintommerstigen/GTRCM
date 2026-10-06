#[derive(Debug, Clone)]
pub struct SefirotSnapshot {
    pub tick: u64,
    pub field_activations: [f64; 7], // Nåværende tilstand i de 7 feltene
    pub mean_coherence: f64,         // Hvor synkronisert nettverket er
    pub population: usize,           // Hvor mange noder som har overlevd entropien
    pub births: usize,               // Antall nye nevroner (Nevrogenese)
    pub deaths: usize,               // Antall nevroner som bukket under for entropi
}