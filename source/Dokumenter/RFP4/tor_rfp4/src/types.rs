use std::net::SocketAddr;

#[derive(Clone, Copy, Debug)]
pub struct RfpPacket {
    pub frequency: f32,
    pub phase: f32,
    pub amplitude: f32,
}

#[derive(Clone, Debug)]
pub struct PeerInfo {
    pub addr: SocketAddr,
}