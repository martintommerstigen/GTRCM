use std::collections::HashMap;
use std::net::SocketAddr;
use std::time::{Duration, Instant};

#[derive(Clone)]
pub struct Peer {
    pub addr: SocketAddr,
    pub last_seen: Instant,
}

pub struct PeerTable {
    peers: HashMap<SocketAddr, Peer>,
}

impl PeerTable {
    pub fn new() -> Self {
        Self {
            peers: HashMap::new(),
        }
    }

    pub fn add(&mut self, addr: SocketAddr) {
        self.peers.insert(addr, Peer {
            addr,
            last_seen: Instant::now(),
        });
    }

    pub fn update(&mut self, addr: SocketAddr) {
        if let Some(p) = self.peers.get_mut(&addr) {
            p.last_seen = Instant::now();
        } else {
            self.add(addr);
        }
    }

    pub fn list(&self) -> Vec<SocketAddr> {
        self.peers.keys().cloned().collect()
    }

    pub fn prune(&mut self) {
        let timeout = Duration::from_secs(30);

        self.peers.retain(|_, p| p.last_seen.elapsed() < timeout);
    }
}