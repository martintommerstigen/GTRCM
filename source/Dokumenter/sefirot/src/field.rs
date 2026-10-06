#[derive(Debug, Clone)]
pub struct Field {
    pub id: usize,
    pub name: String,
    
    // Filteregenskaper (Markov-teppet)
    pub receptivity: f64,     // Hvor lett feltet tar imot signal
    pub stability: f64,       // Hvor mye det motstår endring (Isolasjon)
    pub plasticity: f64,      // Hvor raskt det omformer signal (Læring)
    
    // Intern tilstand
    pub activation: f64,      // Nåværende feltaktivering
    pub memory: f64,          // Treg historisk integrasjon (Holonomi)
    
    // Relasjoner (Graf-struktur)
    pub inputs: Vec<usize>,   // Hvilke felt påvirker meg
    pub outputs: Vec<usize>,  // Hvilke felt påvirker jeg
}

impl Field {
    pub fn new(id: usize, name: &str, receptivity: f64, stability: f64, plasticity: f64) -> Self {
        Self {
            id,
            name: name.to_string(),
            receptivity,
            stability,
            plasticity,
            activation: 0.0,
            memory: 0.0,
            inputs: Vec::new(),
            outputs: Vec::new(),
        }
    }

    pub fn filter(&mut self, incoming: f64, dt: f64) -> f64 {
        // Filtrering = reseptiv respons + treg minneintegrasjon
        let delta = (incoming * self.receptivity) - self.activation;
        self.activation += delta * self.plasticity * dt;

        // Minne = langsom konvergens mot aktivering (Historisk holonomi)
        self.memory += (self.activation - self.memory) * 0.01 * dt;

        // Stabilitet demper ekstreme utslag (Unngår kaotisk eksplosjon)
        self.activation = (self.activation * self.stability).clamp(0.0, 1.0);

        self.activation
    }
}