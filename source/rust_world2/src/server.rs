use warp::Filter;
use warp::ws::{Message, WebSocket};
use futures_util::{StreamExt, SinkExt};
use serde::{Deserialize, Serialize};
use std::sync::Arc;
use tokio::sync::RwLock;
use uuid::Uuid;
use crate::world::World;
use crate::entity::Entity;

#[derive(Deserialize, Serialize, Debug)]
pub struct ClientPayload {
    pub client_id: Uuid,
    pub coherence: f64,
    pub energy: f64,
}

#[derive(Deserialize, Serialize, Debug)]
pub struct ServerPayload {
    pub room_id: Uuid,
    pub ambient_coherence: f64,
    pub ambient_entropy: f64,
    pub resource_flux: f64,
}

pub async fn start_server(world_state: Arc<RwLock<World>>) {
    let world_filter = warp::any().map(move || world_state.clone());

    let ws_route = warp::path("gtrcm")
        .and(warp::ws())
        .and(world_filter.clone())
        .map(|ws: warp::ws::Ws, world| {
            ws.on_upgrade(move |socket| handle_connection(socket, world))
        });

    let state_route = warp::path("state")
        .and(world_filter)
        .and_then(handle_state_request);

    let routes = ws_route.or(state_route);

    println!(">>> PORTAL ÅPEN: ws://0.0.0.0:3030/gtrcm <<<");
    println!(">>> OBSERVATORIUM: http://0.0.0.0:3030/state <<<");

    warp::serve(routes).run(([0, 0, 0, 0], 3030)).await;
}

async fn handle_connection(ws: WebSocket, world_state: Arc<RwLock<World>>) {
    let (mut tx, mut rx) = ws.split();
    println!("[+] 525 koblet til (inkarnasjon klar).");

    while let Some(result) = rx.next().await {
        let msg = match result {
            Ok(msg) => msg,
            Err(e) => {
                eprintln!("[-] WebSocket feil: {}", e);
                break;
            }
        };

        if msg.is_close() { break; }

        if let Ok(text) = msg.to_str() {
            if let Ok(payload) = serde_json::from_str::<ClientPayload>(text) {
                println!("[525] C: {:.3} | E: {:.3}", payload.coherence, payload.energy);

                let mut world = world_state.write().await;
                let mut found = false;

                for room in world.rooms.values_mut() {
                    if let Some(entity) = room.entities.iter_mut().find(|e| e.id == payload.client_id) {
                        entity.coherence = payload.coherence;
                        entity.energy = payload.energy;
                        entity.active = true;
                        found = true;
                        break;
                    }
                }

                if !found {
                    if let Some(room) = world.rooms.values_mut().next() {
                        println!("[WORLD] Inkarnasjon av 525 i rom {:?}", room.id);
                        room.entities.push(Entity::new(payload.client_id, payload.coherence, payload.energy));
                    }
                }

                if let Some(room) = world.rooms.values().next() {
                    let response = ServerPayload {
                        room_id: room.id,
                        ambient_coherence: room.ambient_coherence,
                        ambient_entropy: room.ambient_entropy,
                        resource_flux: room.resource_flux,
                    };

                    if let Ok(json) = serde_json::to_string(&response) {
                        let _ = tx.send(Message::text(json)).await;
                    }
                }
            }
        }
    }

    println!("[-] 525 koblet fra.");
}

async fn handle_state_request(world_state: Arc<RwLock<World>>) -> Result<impl warp::Reply, warp::Rejection> {
    let world = world_state.read().await;

    let snapshot: Vec<_> = world.rooms.values().map(|r| {
        serde_json::json!({
            "room_id": r.id,
            "ambient_coherence": r.ambient_coherence,
            "ambient_entropy": r.ambient_entropy,
            "resource_flux": r.resource_flux,
            "entities": r.entities.iter().map(|e| {
                serde_json::json!({
                    "id": e.id,
                    "coherence": e.coherence,
                    "energy": e.energy,
                    "active": e.active
                })
            }).collect::<Vec<_>>()
        })
    }).collect();

    Ok(warp::reply::json(&snapshot))
}