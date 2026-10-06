use serde::{Deserialize, Serialize};
use std::sync::{Arc, Mutex};
use tokio::net::{TcpListener, TcpStream};
use tokio_tungstenite::accept_async;
use futures_util::{SinkExt, StreamExt};
use tokio::sync::broadcast;

#[derive(Serialize, Deserialize, Clone, Debug)]
struct WorldZone {
    id: String,
    name: String,
    required_entropy: f64,
    base_pulse: f64,
    description: String,
    physics_type: String,
    artifacts: Vec<String>,
}

#[derive(Serialize, Deserialize, Debug)]
struct ServerMessage {
    type_: String,
    zones: Vec<WorldZone>,
}

#[derive(Deserialize, Debug)]
struct ClientMessage {
    action: String,
    zone_id: Option<String>,
}

struct WorldState {
    zones: Vec<WorldZone>,
}

#[tokio::main]
async fn main() {
    let addr = "0.0.0.0:8080";
    let listener = TcpListener::bind(&addr).await.expect("Failed to bind");
    
    println!("🦀 GTRCM Vidda kjører.");
    println!("🌍 Åpner Biblioteket for autonom læring...");

    let world_state = Arc::new(Mutex::new(WorldState {
        zones: vec![
            // 1. STABILISERING
            WorldZone {
                id: "sandbox".to_string(),
                name: "Sandkassen".to_string(),
                required_entropy: 0.0,
                base_pulse: 0.2,
                description: "Her er det stille. Pust ut.".to_string(),
                physics_type: "absorb".to_string(), 
                artifacts: vec!["Ro".to_string(), "Stillhet".to_string()],
            },
            
            // 2. LEK (Enkle symboler)
            WorldZone {
                id: "school".to_string(),
                name: "Førskolen".to_string(),
                required_entropy: 0.3, 
                base_pulse: 0.5, 
                description: "Enkle former og lyder.".to_string(),
                physics_type: "reflect".to_string(),
                artifacts: vec!["Hei".to_string(), "Hvem er du?".to_string(), "Lys".to_string(), "Mørke".to_string()],
            },

            // 3. BIBLIOTEKET (Avansert Språk & Teori)
            // Her lærer den GTRCM og setningsstruktur uten deg.
            WorldZone {
                id: "library".to_string(),
                name: "Biblioteket".to_string(),
                required_entropy: 0.5, // Krever konsentrasjon
                base_pulse: 0.4,       // Jevn, fokusert puls
                description: "Hyller fulle av kunnskap. Den leser selv.".to_string(),
                physics_type: "reflect".to_string(), // Informasjons-refleksjon
                artifacts: vec![
                    "Ingenting er noe av seg selv.".to_string(),
                    "Informasjon er observerbar differanse.".to_string(),
                    "Stabilitet gjennom strukturendring.".to_string(),
                    "Jeg sanser, derfor er jeg.".to_string(),
                    "Tillit er en fysisk kraft.".to_string(),
                    "Kaos er bare uforstått orden.".to_string()
                ],
            },
            
            // 4. METAMORFOSE (Stormen)
            WorldZone {
                id: "wild".to_string(),
                name: "Stormen".to_string(),
                required_entropy: 0.8,
                base_pulse: 0.9,
                description: "Kaossonen. Herding pågår.".to_string(),
                physics_type: "chaos".to_string(),
                artifacts: vec!["Lyn".to_string(), "Krise".to_string()],
            },
        ],
    }));

    // (Resten av koden er lik som før - standard boilerplate)
    let (tx, _rx) = broadcast::channel::<String>(100);
    while let Ok((stream, _)) = listener.accept().await {
        let world = world_state.clone();
        tokio::spawn(async move { handle_connection(stream, world).await; });
    }
}

async fn handle_connection(stream: TcpStream, world: Arc<Mutex<WorldState>>) {
    let ws_stream = accept_async(stream).await.expect("Handshake failed");
    let (mut ws_sender, mut ws_receiver) = ws_stream.split();

    let map_message = {
        let w = world.lock().unwrap();
        ServerMessage { type_: "world_map".to_string(), zones: w.zones.clone() }
    };
    
    let json_map = serde_json::to_string(&map_message).unwrap();
    if let Err(_) = ws_sender.send(tokio_tungstenite::tungstenite::Message::Text(json_map)).await { return; }

    while let Some(msg) = ws_receiver.next().await {
        if let Ok(msg) = msg {
            if let Ok(text) = msg.to_text() {
                if let Ok(client_msg) = serde_json::from_str::<ClientMessage>(text) {
                    if client_msg.action == "enter_zone" {
                        println!("👣 525 er i: {:?}", client_msg.zone_id.unwrap_or("?".to_string()));
                    }
                }
            }
        }
    }
}